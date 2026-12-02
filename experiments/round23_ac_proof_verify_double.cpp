// Independent Fox census: specialize first, then compare exact signed
// edge multisets. Permutation tests are tabled once per pair of images.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Z = uint64_t;
const string abc = "abAB";
struct Mark {
  vector<vector<int>> m;
  vector<int> iv;
  array<int, 4> marks[2];
  bool pass[120][120]{};
  Mark(vector<int> x, vector<int> y, bool orbit) {
    vector<int> id = x;
    sort(id.begin(), id.end());
    vector<vector<int>> elements;
    map<vector<int>, int> idx;
    do {
      idx[id] = elements.size();
      elements.push_back(id);
    } while (next_permutation(id.begin(), id.end()));
    int n = elements.size();
    m.assign(n, vector<int>(n));
    iv.resize(n);
    for (int i = 0; i < n; i++)
      for (int j = 0; j < n; j++) {
        auto v = elements[j];
        for (auto &k : v)
          k = elements[i][k];
        m[i][j] = idx[v];
        if (!m[i][j])
          iv[i] = j;
      }
    int X = idx[x], Y = idx[y], b = m[iv[X]][m[Y][X]], a = m[iv[X]][m[b][X]];
    marks[0] = {a, b, iv[a], iv[b]};
    marks[1] = {b, Y, iv[b], iv[Y]};
    auto orig = [&](string w) {
      int v = 0;
      for (char t : w) {
        int k = t == 'x' ? X : t == 'X' ? iv[X] : t == 'y' ? Y : iv[Y];
        v = m[v][k];
      }
      return v;
    };
    int B = orig("XXYxyXyxYY"), C = orig("XXYYxyXyyxYY");
    auto atom = [&](int g) { return m[m[g][b]][m[iv[g]][iv[b]]]; };
    for (int i = 0; i < n; i++)
      for (int j = 0; j < n; j++) {
        int l = atom(i), r = atom(j);
        if (!orbit) {
          pass[i][j] = m[l][C] == m[B][r];
          continue;
        }
        vector<pair<int, int>> cols;
        int u = l, v = r;
        do {
          cols.push_back({u, v});
          u = m[b][m[u][iv[b]]];
          v = m[b][m[v][iv[b]]];
        } while (u != l || v != r);
        // Generate the subgroup itself, independently of the orbit-on-C
        // implementation.
        vector<int> q{0};
        vector<bool> seen(n * n);
        seen[0] = true;
        for (size_t k = 0; k < q.size(); k++) {
          int a = q[k] / n, b0 = q[k] % n;
          if (m[a][C] == m[B][b0]) {
            pass[i][j] = true;
            break;
          }
          for (auto [h, g] : cols) {
            int z = m[a][h] * n + m[b0][g];
            if (!seen[z]) {
              seen[z] = true;
              q.push_back(z);
            }
          }
        }
      }
  }
  int ev(string const &w, int side) {
    int r = 0;
    for (char t : w)
      r = m[r][marks[side][abc.find(t)]];
    return r;
  }
};
// Directly construct the b-loop/segment/b-loop graph. In it, a right
// generator's power is any path V a^k V^-1. This avoids folding the
// second graph or constructing a product with it.
struct Segment {
  int g[48][4], n = 1, p, q;
  int parent[48];
  int node() {
    assert(n < 48);
    for (int &k : g[n])
      k = -1;
    return n++;
  }
  void edge(int i, int t, int j) {
    g[i][t] = j;
    g[j][t ^ 2] = i;
  }
  int walk(int i, string const &w) {
    for (char c : w) {
      int t = abc.find(c);
      if (g[i][t] < 0) {
        int j = node();
        edge(i, t, j);
      }
      i = g[i][t];
    }
    return i;
  }
  int root(int i) {
    while (i != parent[i])
      i = parent[i];
    return i;
  }
  void link(int i, int j) { parent[root(i)] = root(j); }
  Segment(string x, string target = "AAbaaBB") {
    fill(g[0], g[0] + 4, -1);
    auto l = x.find_first_of("aA"), r = x.find_last_of("aA");
    edge(0, 1, 0);
    if (l != string::npos) {
      int j = walk(0, x.substr(l, r - l + 1));
      edge(j, 1, j);
    }
    p = walk(0, "AbaBB");
    q = walk(0, target);
    for (int i = 0; i < n; i++)
      parent[i] = i;
    for (int i = 0; i < n; i++)
      if (g[i][0] >= 0)
        link(i, g[i][0]);
  }
  bool admits(Z code) {
    int save[48];
    copy(parent, parent + n, save);
    int first[48];
    fill(first, first + n, -1);
    for (int i = 0; i < n; i++) {
      int j = i;
      for (Z v = code; v > 1 && j >= 0; v /= 4)
        j = g[j][v % 4];
      if (j < 0)
        continue;
      int k = save[j];
      while (k != save[k])
        k = save[k];
      if (first[k] < 0)
        first[k] = i;
      else
        link(i, first[k]);
    }
    bool ok = root(p) == root(q);
    copy(save, save + n, parent);
    return ok;
  }
};
Z stripped_code(string const &w) {
  size_t l = w.find_first_of("bB"), r = w.find_last_of("bB");
  Z code = 1;
  if (l != string::npos)
    for (size_t i = r + 1; i-- > l;)
      code = 4 * code + abc.find(w[i]);
  return code;
}
struct Row {
  int mark;
  Z code;
};
using Table = unordered_map<string, vector<Row>>;
struct Search {
  int n;
  Mark four{{0, 1, 3, 2}, {1, 2, 0, 3}, false},
      five{{0, 1, 3, 4, 2}, {2, 3, 1, 0, 4}, true};
  Table tab[2];
  Z terms[65], goal[2][2][65]{}, fox = 0, a4 = 0, a5 = 0, free_count = 0;
  Search(int N) : n(N) {
    Z t = 173;
    for (auto &z : terms) {
      t ^= t << 13;
      t ^= t >> 7;
      t ^= t << 17;
      z = t;
    }
    auto geometric = [&](int k, int shift) {
      Z h = 0;
      for (int i = min(0, k); i < max(0, k); i++)
        h += (k < 0 ? -1 : 1) * terms[i + shift + 32];
      return h;
    };
    for (int s : {-1, 1})
      for (int i = -n; i <= n; i++) {
        // i is the horizontal endpoint, hence lambda=i on the left, mu=-i on
        // the right.
        goal[0][s > 0][32 + i] = s * terms[32] - geometric(s - i, -1);
        goal[1][s > 0][32 + i] = s * terms[30] - geometric(s + i, 0);
      }
  }
  string exact(string const &w, int side, int s) {
    int i = 0, j = 0;
    map<pair<int, int>, int> h;
    for (char c : w) {
      int e = c < 'a' ? -1 : 1;
      if ((c | 32) == 'a') {
        if (!side)
          h[{i - (e < 0), j}] -= e;
        i += e;
      } else {
        if (side)
          h[{i, j - (e < 0) - 1}] += e;
        j += e;
      }
    }
    if (!side)
      h[{-2, 0}] += s;
    string z;
    for (auto [k, e] : h)
      if (e) {
        z += char(32 + k.first);
        z += char(32 + k.second);
        z += char(32 + e);
      }
    return z;
  }
  void walk(int side, string &w, int i, int j, Z hash) {
    for (int s : {-1, 1})
      if (!(i + j) && hash == goal[side][s > 0][32 + i]) {
        string k = exact(w, side, s);
        int m4 = four.ev(w, side), m5 = five.ev(w, side), m = m4 * 120 + m5;
        if (side)
          tab[s > 0][k].push_back({m, stripped_code(w)});
        else {
          auto it = tab[s > 0].find(k);
          if (it == tab[s > 0].end())
            continue;
          Segment graph(w);
          for (auto r : it->second) {
            fox++;
            if (!four.pass[m4][r.mark / 120])
              continue;
            a4++;
            if (!five.pass[m5][r.mark % 120])
              continue;
            a5++;
            if (graph.admits(r.code))
              free_count++;
          }
        }
      }
    if ((int)w.size() == n)
      return;
    for (char c : abc) {
      if (!w.empty() && (w.back() ^ 32) == c)
        continue;
      int e = c < 'a' ? -1 : 1;
      bool hor = (c | 32) == 'a';
      int x = i + (hor ? e : 0), y = j + (hor ? 0 : e);
      if (abs(x + y) > n - (int)w.size() - 1)
        continue;
      Z h = hash;
      if (hor && !side)
        h += e * terms[j + 32];
      else if (!hor && side)
        h += e * terms[i + 32];
      w += c;
      walk(side, w, x, y, h);
      w.pop_back();
    }
  }
};
int main(int argc, char **argv) {
  if (argc < 2)
    return 2;
  int n = stoi(argv[1]);
  assert(n <= 26);
  Search c(n);
  string w;
  auto inverse = [](string z) {
    reverse(z.begin(), z.end());
    for (char &c : z)
      c ^= 32;
    return z;
  };
  for (string x : {"a", "abba", "AbA"}) {
    string y = "bAb", L = x + "b" + inverse(x) + "B",
           R = y + "a" + inverse(y) + "A";
    string raw = inverse(L) + "AbaBB" + R, target;
    for (char t : raw) {
      if (!target.empty() && target.back() == (t ^ 32))
        target.pop_back();
      else
        target += t;
    }
    Segment ctrl(x, target);
    assert(ctrl.admits(stripped_code(y)));
  }

  c.walk(1, w, 0, 0, 0);
  c.walk(0, w, 0, 0, 0);
  cout << "{\"limit\":" << n << ",\"fox\":" << c.fox << ",\"four\":" << c.a4
       << ",\"five\":" << c.a5 << ",\"free\":" << c.free_count << "}\n";
}
