#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
int d, A = 2;
struct Graph {
  vector<array<int, 3>> e{{1, 1, 0}, {0, 0, -1}};
  int p, q;
  vector<string> alphabet;
  int node() {
    e.push_back({-1, -1, -1});
    return e.size() - 1;
  }
  void ring(int i) {
    if (e[i][2] >= 0)
      return;
    int j = i;
    for (int k = 1; k < d; k++) {
      int v = node();
      e[j][2] = v;
      j = v;
    }
    e[j][2] = i;
  }
  int path(string w) {
    int i = 0;
    for (char t : w) {
      if ((t | 32) == 'a') {
        int k = t == 'A';
        if (e[i][k] < 0) {
          int j = node();
          e[i][k] = j;
          e[j][1 - k] = i;
        }
        i = e[i][k];
      } else {
        ring(i);
        for (int k = 0; k < (t == 'b' ? 1 : d - 1); k++)
          i = e[i][2];
      }
    }
    return i;
  }
  Graph(string X, int o) {
    vector<array<int, 3>> arcs;
    int nv = 1;
    auto addpath = [&](string w, bool loop) {
      int i = 0;
      for (int k = 0; k < (int)w.size(); k++) {
        int j = loop && k + 1 == (int)w.size() ? 0 : nv++;
        char c = w[k];
        int t = (c | 32) == 'b';
        if (c >= 'a')
          arcs.push_back({i, t, j});
        else
          arcs.push_back({j, t, i});
        i = j;
      }
      return i;
    };
    addpath("b", true);
    addpath(X, true);
    int ip = addpath(o ? "aaBAb" : "AbaBB", false),
        iq = addpath(o ? "aaBBAbb" : "AAbaaBB", false);
    int original = nv;
    for (int i = 0; i < original; i++) {
      int j = i;
      for (int z = 1; z <= d; z++) {
        int k = z == d ? i : nv++;
        arcs.push_back({j, 1, k});
        j = k;
      }
    }
    vector<int> parent(nv);
    iota(parent.begin(), parent.end(), 0);
    auto root = [&](int j) {
      while (parent[j] != j)
        j = parent[j];
      return j;
    };
    while (true) {
      bool done = true;
      map<pair<int, int>, int> dest;
      auto eq = [&](int x, int t, int y) {
        auto [it, ok] = dest.emplace(make_pair(root(x), t), root(y));
        if (!ok && root(it->second) != root(y)) {
          parent[root(y)] = root(it->second);
          done = false;
        }
      };
      for (auto [x, t, y] : arcs) {
        eq(x, t, y);
        eq(y, t + 2, x);
      }
      if (done)
        break;
    }
    e.clear();
    map<int, int> ix;
    for (int j = 0; j < nv; j++)
      if (!ix.count(root(j)))
        ix[root(j)] = node();
    for (auto [i, t, j] : arcs) {
      int u = ix[root(i)], v = ix[root(j)];
      if (t)
        e[u][2] = v;
      else {
        e[u][0] = v;
        e[v][1] = u;
      }
    }
    p = ix[root(ip)];
    q = ix[root(iq)];
    for (int t = 0; t <= d; t++) {
      string m;
      for (int i = 0; i < (int)e.size(); i++) {
        int j = i;
        if (t < 2)
          j = e[i][t];
        else
          for (int k = 1; k < t; k++)
            j = e[j][2];
        m += char(1 + j);
      }
      alphabet.push_back(m);
    }
    assert(e.size() < 125);
  }
  Graph(int o, string offset = "", string custom = "") {
    p = path(custom.empty() ? (o ? "aaBAb" : "AbaBB") : offset);
    q = path(custom.empty() ? (o ? "aaBBAbb" : "AAbaaBB") : custom);
    int n = e.size();
    for (int i = 0; i < n; i++)
      ring(i);
    for (int t = 0; t <= d; t++) {
      string b;
      for (int i = 0; i < (int)e.size(); i++) {
        int j = i;
        if (t < 2)
          j = e[i][t];
        else
          for (int k = 1; k < t; k++)
            j = e[j][2];
        b += char(1 + j);
      }
      alphabet.push_back(b);
    }
  }
};
struct Word {
  string f, w;
  int first, last, c, types, phase, flux, rank;
};
vector<Word> language(Graph const &h, bool stem) {
  string id;
  for (int i = 1; i <= (int)h.e.size(); i++)
    id += char(i);
  vector<Word> q{{id, "", -1, -1, 0, 0, 0, 0, int(id.size())}}, res;
  if (stem)
    res = q;
  unordered_set<string> seen;
  for (size_t k = 0; k < q.size(); k++) {
    auto z = q[k];
    for (int t = 0; t <= d; t++) {
      int first = z.first < 0 ? t : z.first;
      if ((stem && z.first < 0 && t < 2) ||
          (z.last >= 0 && z.last < 2 && t == 1 - z.last) ||
          (z.last >= 2 && t >= 2))
        continue;
      string f = z.f;
      int rank = 0;
      for (char &v : f) {
        if (v)
          v = h.alphabet[t][v - 1];
        rank += v != 0;
      }
      if (!rank)
        continue;
      int inc = t >= 2 ? t - 1 : 0;
      int c = (z.c + inc) % d, phase = z.phase ^ (t < 2),
          flux = (z.flux + (z.phase ? -inc : inc) + d) % d,
          types = z.types | (t < 2 ? 1 : 2);
      string key = f + char(first) + char(t) + char(c) + char(phase) +
                   char(flux) + char(types);
      if (!seen.insert(key).second)
        continue;
      string w = z.w + (t < 2 ? (t ? 'A' : 'a') : char('0' + inc));
      Word v{f, w, first, t, c, types, phase, flux, rank};
      q.push_back(v);
      if (stem || types == 2 ||
          !(first < 2 && t == 1 - first ||
            first >= 2 && t >= 2 && (first + t - 2) % d == 0))
        res.push_back(v);
    }
  }
  return res;
}
bool joins(Graph const &h, Word const &s, Word const &j, int C, int mod) {
  int n = h.e.size();
  vector<vector<pair<int, int>>> graph(2 * n);
  auto edge = [&](int i, int k, int t) {
    if (k < 0)
      return;
    graph[i].push_back({k, t});
    graph[k].push_back({i, -t});
  };
  for (int i = 0; i < n; i++) {
    edge(i, h.e[i][0], 1);
    if (s.f[i])
      edge(i, n + s.f[i] - 1, 0);
    if (j.f[i])
      edge(n + i, n + j.f[i] - 1, 2);
  }
  // Images of cotree cycles, plus the unique tree path, in H(Z/mod).
  using V = array<int, 3>;
  auto mul = [&](V x, V y) {
    return V{(x[0] + y[0]) % mod, (x[1] + y[1]) % mod,
             (x[2] + y[2] + x[0] * y[1]) % mod};
  };
  auto inv = [&](V x) {
    return V{(mod - x[0]) % mod, (mod - x[1]) % mod,
             (mod - x[2] + x[0] * x[1]) % mod};
  };
  V zero{};
  vector<int> seen(2 * n);
  vector<V> tree(2 * n);
  vector<int> list{h.p};
  seen[h.p] = 1;
  set<V> cycles;
  for (size_t k = 0; k < list.size(); k++) {
    int i = list[k];
    for (auto [l, t] : graph[i]) {
      V v = {(mod + (t == 1) - (t == -1)) % mod,
             (mod + (t == 2) - (t == -2)) % mod, 0},
        z = mul(tree[i], v);
      if (!seen[l]) {
        seen[l] = 1;
        tree[l] = z;
        list.push_back(l);
      } else {
        v = mul(z, inv(tree[l]));
        if (v != zero)
          cycles.insert(v);
      }
    }
  }
  if (!seen[h.q])
    return false;
  V target = mul({0, 0, (3 * mod - A - C) % mod}, inv(tree[h.q]));
  if (target == zero)
    return true;
  set<V> vis{zero};
  vector<V> todo{zero};
  for (size_t k = 0; k < todo.size(); k++)
    for (V v : cycles) {
      V z = mul(todo[k], v);
      if (z == target)
        return true;
      if (vis.insert(z).second)
        todo.push_back(z);
    }
  return false;
}
string inverse_word(string w) {
  reverse(w.begin(), w.end());
  for (char &t : w)
    t ^= 32;
  return w;
}
void controls() {
  d = 6;
  string left = "aabAAB";
  for (string y : {"baBaB", "baBAB", "B"}) {
    string right = y + "a" + inverse_word(y) + "A";
    Graph h(0, "", inverse_word(left) + right);
    string sw = y == "baBaB" ? "1" : y == "baBAB" ? "1a" : "";
    string jw = y == "baBaB" ? "a5a" : "5";
    auto make = [&](string w) {
      string f;
      for (int i = 0; i < (int)h.e.size(); i++) {
        int j = i;
        for (char c : w) {
          int t = c == 'a' ? 0 : c == 'A' ? 1 : 1 + c - '0';
          j = h.alphabet[t][j] - 1;
          if (j < 0)
            break;
        }
        f += char(1 + j);
      }
      return Word{f, w};
    };
    assert(joins(h, make(sw), make(jw), -1, 6));
  }
}
int main(int argc, char **argv) {
  if (argc == 2 && string(argv[1]) == "--control") {
    controls();
    cout << "three positive paths accepted\n";
    return 0;
  }
  d = stoi(argv[1]);
  assert(d == 6 || d == 12);
  int o = stoi(argv[2]);
  string X = argc > 3 ? argv[3] : "aa";
  A = count(X.begin(), X.end(), 'a') - count(X.begin(), X.end(), 'A');
  Graph h(X, o);
  auto ss = language(h, true), dd = language(h, false);
  cout << "{\"orientation\":" << o << ",\"vertices\":" << h.e.size()
       << ",\"stem_states\":" << ss.size() << ",\"core_states\":" << dd.size()
       << ",\"rows\":[";
  for (int C : {1 - A, -1 - A}) {
    map<pair<string, string>, bool> memo;
    map<pair<bool, bool>, int> count;
    set<pair<string, string>> examples;
    vector<Word> stems;
    for (auto const &s : ss) {
      auto reaches = [&](int i) {
        int at = i;
        for (int t : {0, 1}) {
          i = at;
          do {
            if (s.f[i])
              return true;
            i = h.e[i][t];
          } while (i >= 0 && i != at);
        }
        return false;
      };
      if (reaches(h.p) && reaches(h.q))
        stems.push_back(s);
    }
    for (auto const &s : stems)
      for (auto const &j : dd) {
        if (j.c != (5 * d + C) % d || j.types == 1)
          continue;
        if (s.w.empty() && (j.first < 2 || j.last < 2))
          continue;
        if (!s.w.empty() &&
            (s.last >= 2 && (j.first >= 2 || j.last >= 2) ||
             s.last < 2 && (j.first == 1 - s.last || j.last == s.last)))
          continue;
        int f =
            ((j.phase ? 2 : 0) * s.flux + (s.phase ? -1 : 1) * j.flux + 3 * d) %
            d;
        if (f != 1 && f != d - 1)
          continue;
        bool tors = j.types == 2;

        int mod = tors ? d / gcd(d, j.c) : 6;
        auto key = make_pair(s.f, j.f + char(mod));
        auto it = memo.find(key);
        if (it == memo.end())
          it = memo.emplace(key, joins(h, s, j, C, mod)).first;
        if (it->second) {
          count[{tors, !s.w.empty()}]++;
          examples.insert({s.w, j.w});
        }
      }
    if (C == -1 - A)
      cout << ",";
    cout << "{\"charge\":" << C << ",\"passing\":[";
    bool first = true;
    for (auto [s, j] : examples) {
      if (!first)
        cout << ",";
      first = false;
      cout << "[\"" << s << "\",\"" << j << "\"]";
    }
    cout << "]}";
  }
  cout << "]}\n";
}
