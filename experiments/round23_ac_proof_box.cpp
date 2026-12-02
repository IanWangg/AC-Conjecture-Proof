// Exact two-variable Fox join. A 64-bit fingerprint selects buckets;
// signed lattice edges are recounted before either finite test.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>
#include <cassert>
#include <omp.h>
using namespace std;
using U = uint64_t;
using Edge = pair<int, int>;
using Flow = map<Edge, int>;
const string alphabet = "abAB", P = "AbaBB", Q = "AAbaaBB";
int idx(char c) { return alphabet.find(c); }
string inverse(string s) {
  reverse(s.begin(), s.end());
  for (auto &c : s)
    c ^= 32;
  return s;
}
string decode(U c) {
  string w;
  while (c > 1) {
    w += alphabet[c % 4];
    c /= 4;
  }
  reverse(w.begin(), w.end());
  return w;
}
U mix(U x) {
  x += 0x9e3779b97f4a7c15ULL;
  x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
  x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
  return x ^ (x >> 31);
}
U hashes[66][66];
U at(int i, int j) { return hashes[i + 32][j + 32]; }
Flow derivative(const string &w, int axis) {
  int i = 0, j = 0;
  Flow out;
  for (char c : w) {
    int t = idx(c), s = t < 2 ? 1 : -1;
    if ((t % 2) == axis)
      out[{i - (t == 2), j - (t == 3) - axis}] += s;
    if (t % 2)
      j += s;
    else
      i += s;
  }
  return out;
}
struct Graph {
  vector<array<int, 4>> adj;
  vector<int> par;
  int vertex() {
    int n = par.size();
    par.push_back(n);
    adj.push_back({-1, -1, -1, -1});
    return n;
  }
  int root(int n) { return n == par[n] ? n : par[n] = root(par[n]); }
  void join(int p, int q) {
    p = root(p);
    q = root(q);
    if (p == q)
      return;
    par[q] = p;
    auto old = adj[q];
    for (int t = 0; t < 4; t++)
      if (old[t] >= 0) {
        p = root(p);
        int v = adj[p][t];
        if (v < 0)
          adj[p][t] = old[t];
        else
          join(v, old[t]);
      }
  }
  int read(int p, string const &w) {
    for (char c : w) {
      int t = idx(c);
      p = root(p);
      int v = adj[p][t];
      if (v < 0) {
        v = vertex();
        adj[p][t] = v;
        adj[v][t ^ 2] = p;
      }
      p = v;
    }
    return root(p);
  }
  void loop(string const &w) {
    int v = read(0, w);
    join(0, v);
  }
  Graph() { vertex(); }
};
bool freepass(string const &x, string const &y, string const &q = Q) {
  Graph h, k;
  h.loop("b");
  h.loop(x + "b" + inverse(x));
  k.loop("a");
  k.loop(y + "a" + inverse(y));
  int l = h.read(0, P), r = h.read(0, q), n = k.adj.size(), o = k.root(0);
  vector<int> stack{l * n + o};
  vector<bool> seen(h.adj.size() * n);
  seen[stack[0]] = true;
  for (size_t j = 0; j < stack.size(); j++) {
    int v = stack[j] / n, w = stack[j] % n;
    if (v == r && w == o)
      return true;
    for (int t = 0; t < 4; t++) {
      int a = h.adj[v][t], b = k.adj[w][t];
      if (a < 0 || b < 0)
        continue;
      int z = h.root(a) * n + k.root(b);
      if (!seen[z]) {
        seen[z] = true;
        stack.push_back(z);
      }
    }
  }
  return false;
}
struct Mark {
  int m[120][120]{}, iv[120], left[4], right[4], b, B, C;
  int eval(string const &w, int const *z) {
    int v = 0;
    for (char c : w)
      v = m[v][z[idx(c)]];
    return v;
  }
  Mark(vector<int> x, vector<int> y) {
    int n = x.size();
    vector<int> id(n);
    for (int i = 0; i < n; i++)
      id[i] = i;
    vector<vector<int>> ps;
    map<vector<int>, int> num;
    do {
      num[id] = ps.size();
      ps.push_back(id);
    } while (next_permutation(id.begin(), id.end()));
    for (int i = 0; i < (int)ps.size(); i++)
      for (int j = 0; j < (int)ps.size(); j++) {
        vector<int> p(n);
        for (int k = 0; k < n; k++)
          p[k] = ps[i][ps[j][k]];
        m[i][j] = num.at(p);
        if (!m[i][j])
          iv[i] = j;
      }
    int X = num[x], Y = num[y];
    b = m[iv[X]][m[Y][X]];
    int a = m[iv[X]][m[b][X]];
    left[0] = a;
    left[1] = b;
    right[0] = b;
    right[1] = Y;
    for (int i = 0; i < 2; i++) {
      left[i + 2] = iv[left[i]];
      right[i + 2] = iv[right[i]];
    }
    B = m[eval(P, left)][iv[X]];
    C = m[eval(Q, left)][iv[X]];
  }
  int atom(int w) { return m[m[w][b]][m[iv[w]][iv[b]]]; }
  bool pass(string const &x, string const &y, bool orbit) {
    int l = atom(eval(x, left)), r = atom(eval(y, right));
    if (!orbit)
      return m[l][C] == m[B][r];
    vector<pair<int, int>> g;
    int u = l, v = r;
    do {
      g.push_back({u, iv[v]});
      u = m[iv[b]][m[u][b]];
      v = m[iv[b]][m[v][b]];
    } while (u != l || v != r);
    bool seen[120]{};
    seen[C] = true;
    vector<int> q{C};
    for (size_t i = 0; i < q.size(); i++) {
      if (q[i] == B)
        return true;
      for (auto [j, k] : g) {
        int z = m[j][m[q[i]][k]];
        if (!seen[z]) {
          seen[z] = true;
          q.push_back(z);
        }
      }
    }
    return false;
  }
};
template <class F>
void walk(int n, int depth, U code, int last, int i, int j, U hash, int ax,
          F &callback) {
  if (i + j == 0)
    callback(code, hash);
  if (depth == n)
    return;
  for (int t = 0; t < 4; t++) {
    if ((last ^ 2) == t)
      continue;
    int e = t < 2 ? 1 : -1, a = i + (t % 2 == 0 ? e : 0),
        b = j + (t % 2 ? e : 0);
    if (abs(a + b) > n - depth - 1)
      continue;
    U h = hash;
    if (t % 2 == ax)
      h += e * at(min(i, a), min(j, b) - ax);
    walk(n, depth + 1, 4 * code + t, t, a, b, h, ax, callback);
  }
}
int main(int argc, char **argv) {
  if (argc < 2)
    return 2;
  int n = stoi(argv[1]);
  assert(n <= 26);
  for (int i = 0; i < 66; i++)
    for (int j = 0; j < 66; j++)
      hashes[i][j] = mix(66 * i + j);
  Mark four({0, 1, 3, 2}, {1, 2, 0, 3}), five({0, 1, 3, 4, 2}, {2, 3, 1, 0, 4});
  vector<pair<U, U>> store;
  auto put = [&](U c, U h) { store.emplace_back(h, c); };
  walk(n, 0, 1, 8, 0, 0, 0, 1, put);
  sort(store.begin(), store.end());
  U fox = 0, f4 = 0, f5 = 0, freetest = 0, control = 0;
// Partition left walks by two-letter prefix. Empty word handled separately.
#pragma omp parallel for schedule(dynamic)                                     \
    reduction(+ : fox, f4, f5, freetest, control)
  for (int part = -1; part < 16; part++) {
    auto match = [&](U code, U h) {
      for (int s : {1, -1}) {
        U target = s * at(-2, 0) - h;
        auto it =
            lower_bound(store.begin(), store.end(), make_pair(target, U(0)));
        for (; it != store.end() && it->first == target; it++) {
          string x = decode(code), y = decode(it->second);
          auto flow = derivative(x, 0);
          for (auto [k, v] : derivative(y, 1))
            flow[k] += v;
          flow[{-2, 0}] -= s;
          if (any_of(flow.begin(), flow.end(),
                     [](auto kv) { return kv.second != 0; }))
            continue;
          fox++;
          if (!four.pass(x, y, false))
            continue;
          f4++;
          if (!five.pass(x, y, true))
            continue;
          f5++;
          if (!control) {
            assert(freepass(x, y,
                            inverse(x + "b" + inverse(x) + "B") + P + y + "a" +
                                inverse(y) + "A"));
            control++;
          }
          if (freepass(x, y)) {
            freetest++;
#pragma omp critical
            cerr << "survivor " << s << " " << x << " " << y << "\n";
          }
        }
      }
    };
    if (part < 0) {
      match(1, 0);
      continue;
    }
    int t = part / 4, v = part % 4;
    if ((t ^ 2) == v)
      continue;
    int i = 0, j = 0;
    U h = 0;
    for (int k : {t, v}) {
      int e = k < 2 ? 1 : -1;
      if (k % 2)
        j += e;
      else {
        h += e * at(i - (e < 0), j);
        i += e;
      }
    }
    walk(n, 2, 16 + 4 * t + v, v, i, j, h, 0, match);
  }
  cout << "{\"limit\":" << n << ",\"balanced\":" << store.size()
       << ",\"fox\":" << fox << ",\"four\":" << f4 << ",\"five\":" << f5
       << ",\"free\":" << freetest << "}\n";
}
