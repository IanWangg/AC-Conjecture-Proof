// Independent counter automaton and integral Heisenberg membership.
// Does not use the off-diagonal circuit parametrization or the primary solver.
#include "round23_ac_proof_stream.hpp"
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <omp.h>
using namespace std;
using I = int64_t;
const string letters = "abAB";
char ic(char c) { return c ^ 32; }
string inverse(string w) {
  reverse(w.begin(), w.end());
  for (char &c : w)
    c = ic(c);
  return w;
}
bool reduced(string const &w) {
  for (size_t i = 1; i < w.size(); i++)
    if (w[i] == ic(w[i - 1]))
      return false;
  return true;
}
int num(string const &w, char c) {
  return count(w.begin(), w.end(), c) + count(w.begin(), w.end(), ic(c));
}
int exponent(string const &w, char c) {
  return count(w.begin(), w.end(), c) - count(w.begin(), w.end(), ic(c));
}
struct Marked {
  vector<array<int, 4>> tr;
  int p, q;
  int vertex() {
    tr.push_back({-1, -1, -1, -1});
    return tr.size() - 1;
  }
  void add(int i, int t, int j) {
    assert(tr[i][t] < 0 && tr[j][t ^ 2] < 0);
    tr[i][t] = j;
    tr[j][t ^ 2] = i;
  }
  int read(int i, string const &w) {
    for (char c : w) {
      int t = letters.find(c);
      if (tr[i][t] < 0) {
        int j = vertex();
        add(i, t, j);
      }
      i = tr[i][t];
    }
    return i;
  }
  Marked(string const &s, string const &d, string const &P, string const &Q) {
    vertex();
    add(0, 1, 0);
    int root = read(0, s), i = root;
    for (size_t j = 0; j < d.size(); j++) {
      int k = j + 1 == d.size() ? root : vertex();
      add(i, letters.find(d[j]), k);
      i = k;
    }
    p = read(0, P);
    q = read(0, Q);
  }
};
struct Weight {
  I a = 0, b = 0, c = 0;
};
Weight compose(Weight x, Weight y) {
  return {x.a + y.a, x.b + y.b, x.c + y.c + x.a * y.b};
}
Weight neg(Weight x) { return {-x.a, -x.b, -x.c + x.a * x.b}; }
Weight times(Weight x, I k) {
  return {k * x.a, k * x.b, k * x.c + k * (k - 1) / 2 * x.a * x.b};
}
bool same(Weight x, Weight y) { return x.a == y.a && x.b == y.b && x.c == y.c; }
I gcdx(I a, I b) { return b ? gcdx(b, a % b) : abs(a); }
bool span(vector<Weight> g, Weight t) {
  if (g.empty())
    return same(t, {});
  if (g.size() == 1) {
    auto x = g[0];
    for (auto [a, b] : {pair<I, I>{x.a, t.a}, {x.b, t.b}, {x.c, t.c}})
      if (a)
        return b % a == 0 && same(times(x, b / a), t);
    return same(t, {});
  }
  assert(g.size() == 2);
  auto x = g[0], y = g[1];
  I det = x.a * y.b - x.b * y.a;
  if (det) {
    I n = t.a * y.b - t.b * y.a, m = x.a * t.b - x.b * t.a;
    return n % det == 0 && m % det == 0 &&
           (t.c - compose(times(x, n / det), times(y, m / det)).c) % det == 0;
  }
  // In an abelian Heisenberg subgroup (a,b,2c-ab) adds exactly.
  array<I, 3> a{x.a, x.b, 2 * x.c - x.a * x.b},
      b{y.a, y.b, 2 * y.c - y.a * y.b}, v{t.a, t.b, 2 * t.c - t.a * t.b};
  for (int i = 0; i < 3; i++)
    for (int j = i + 1; j < 3; j++) {
      I d = a[i] * b[j] - b[i] * a[j];
      if (!d)
        continue;
      I n = v[i] * b[j] - v[j] * b[i], m = a[i] * v[j] - a[j] * v[i];
      if (n % d || m % d)
        return false;
      for (int k = 0; k < 3; k++)
        if (n / d * a[k] + m / d * b[k] != v[k])
          return false;
      return true;
    }
  for (int i = 0; i < 3; i++)
    if (a[i] || b[i]) {
      I k = a[i] ? a[i] : b[i];
      auto z = a[i] ? a : b;
      for (int j = 0; j < 3; j++)
        if (v[j] * k != v[i] * z[j])
          return false;
      return v[i] % gcdx(a[i], b[i]) == 0;
    }
  return same(t, {});
}
bool check(Marked const &h, string const &s, string const &d, int area) {
  // The bridge and core are literal words. Walk the ordinary pullback,
  // recording right Schreier-basis values on its spanning tree.
  Marked k(s, d, "", ""); // constructed with b distinguished, so inputs are
                          // swapped below by caller
  int n = k.tr.size(), far = s.size();
  vector<int> seen(h.tr.size() * n, -1), queue;
  vector<Weight> pot;
  vector<Weight> cycles;
  vector<int> reverse_edge;
  auto id = [&](int i, int j) { return i * n + j; };
  int first = id(h.p, 0), goal = id(h.q, 0);
  queue = {first};
  pot = {{}};
  reverse_edge = {-1};
  seen[first] = 0;
  for (size_t z = 0; z < queue.size(); z++) {
    int i = queue[z] / n, j = queue[z] % n;
    for (int u = 0; u < 4; u++) {
      if (reverse_edge[z] == u)
        continue;
      int v = u ^ 1;
      int x = h.tr[i][u], y = k.tr[j][v];
      if (x < 0 || y < 0)
        continue;
      Weight tag;
      if (j == 0 && y == 0 && (v % 2))
        tag.a = v < 2 ? 1 : -1;
      int edge = letters.find(d.back()), last = far + d.size() - 1;
      if (j == last && v == edge)
        tag.b = 1;
      if (j == far && v == (edge ^ 2))
        tag.b = -1;
      Weight next = compose(pot[z], tag);
      int dest = id(x, y), j0 = seen[dest];
      if (j0 < 0) {
        seen[dest] = queue.size();
        queue.push_back(dest);
        pot.push_back(next);
        reverse_edge.push_back(u ^ 2);
      } else if (j0 < (int)z || (j0 == (int)z && u < 2)) {
        auto c = compose(next, neg(pot[j0]));
        cycles.push_back(c);
      }
    }
  }
  return seen[goal] >= 0 &&
         span(cycles, compose({0, 0, area}, neg(pot[seen[goal]])));
}
int opposite_cutoff = -1;
struct Opt {
  string w, map;
  int c;
};
int bound(Marked const &h) {
  int n = h.tr.size(), m = 0;
  vector<int> seen(n * n);
  for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++) {
      int st = i * n + j;
      if (seen[st])
        continue;
      vector<int> q{st};
      seen[st] = 1;
      int directed = 0;
      for (size_t k = 0; k < q.size(); k++)
        for (int t = 0; t < 4; t++) {
          int x = h.tr[q[k] / n][t], y = h.tr[q[k] % n][t];
          if (x < 0 || y < 0)
            continue;
          directed++;
          int z = x * n + y;
          if (!seen[z]) {
            seen[z] = 1;
            q.push_back(z);
          }
        }
      assert(directed / 2 <= int(q.size()));
      m = max(m, int(q.size()));
    }
  return m;
}
vector<Opt> generate(Marked const &h, int A, bool stem) {
  int n = h.tr.size(), lim = abs(A) + 1 + 2 * bound(h);
  string identity(n, 0);
  for (int i = 0; i < n; i++)
    identity[i] = 1 + i;
  struct State {
    string f, w;
    int c, k;
  };
  vector<State> todo{{identity, "", 0, 0}};
  unordered_set<string> seen, kout;
  vector<Opt> out;
  if (stem)
    out.push_back({"", identity, 0});
  for (size_t j = 0; j < todo.size(); j++) {
    State z = todo[j];
    for (int t = 0; t < 4; t++) {
      char c = letters[t];
      if (!z.w.empty() && z.w.back() == ic(c))
        continue;
      if (stem && z.w.empty() && !(t % 2))
        continue;
      int next = stem ? 0 : z.c + (t == 1) - (t == 3);
      if (abs(next) > lim)
        continue;
      string f(n, 0);
      int rank = 0;
      for (int i = 0; i < n; i++)
        if (z.f[i]) {
          int y = h.tr[(unsigned char)z.f[i] - 1][t];
          if (y >= 0) {
            f[i] = 1 + y;
            rank++;
          }
        }
      if (rank < 2)
        continue;
      int k = min(2, z.k + (t % 2));
      char first = z.w.empty() ? c : z.w[0];
      string key = f + first + c + char(k);
      key += char(min<int>(opposite_cutoff + 1, z.w.size() + 1));
      key += char((next + lim) >> 8);
      key += char((next + lim) & 255);
      if (!seen.insert(key).second)
        continue;
      string w = z.w + c;
      todo.push_back({f, w, next, k});
      if ((stem || ((abs(A + next) == 1) && first != ic(c))) &&
          kout.insert(key).second)
        out.push_back({w, f, next});
    }
  }
  return out;
}
string sw(string w) {
  for (char &c : w)
    c = letters[letters.find(c) ^ 1];
  return w;
}
bool has_repeated_prefix(Marked const &h, int length) {
  // Propagate the set of all simultaneous starting vertices. Prefixes
  // whose domain has only one point can be discarded immediately.
  vector<int> starts(h.tr.size());
  for (int i = 0; i < (int)starts.size(); i++)
    starts[i] = i;
  auto step = [&](auto &&step, vector<int> const &ends, int last,
                  int depth) -> bool {
    if (!depth)
      return true;
    for (int t = 0; t < 4; t++)
      if (t != last) {
        vector<int> next;
        for (int i : ends)
          if (h.tr[i][t] >= 0)
            next.push_back(h.tr[i][t]);
        if (next.size() > 1 && step(step, next, t ^ 2, depth - 1))
          return true;
      }
    return false;
  };
  return step(step, starts, -1, length);
}
bool work(string const &s, string const &d, int orientation, string custom = "",
          int minimum_repeat = 0) {
  Marked h(s, d, orientation ? "aaBAb" : "AbaBB",
           custom.empty() ? (orientation ? "aaBBAbb" : "AAbaaBB") : custom);
  int A = exponent(d, 'a');
  if (minimum_repeat && !has_repeated_prefix(h, minimum_repeat))
    return false;
  auto S = generate(h, A, true), D = generate(h, A, false);
  for (auto &c : D)
    for (auto &v : S) {
      if (int(v.w.size() + c.w.size()) <= opposite_cutoff)
        continue;
      if (!v.w.empty() &&
          (v.w.back() == ic(c.w[0]) || v.w.back() == c.w.back()))
        continue;
      if (v.w.empty() && ((c.w[0] | 32) != 'b' || (c.w.back() | 32) != 'b' ||
                          num(c.w, 'b') < 2))
        continue;
      if (check(h, sw(v.w), sw(c.w), -(A + c.c)))
        return true;
    }
  return false;
}
#ifndef R23_SKELETON_LIBRARY
int main(int argc, char **argv) {
  if (argc == 2 && string(argv[1]) == "--compressed") {
    int tested = 0, success = 0;
    for (string w : {"abaBA", "aBabA", "AbaBa", "ABaba"})
      for (int o : {0, 1}) {
        string s, d = w;
        while (d.size() > 1 && d.front() == ic(d.back())) {
          s += d.front();
          d = d.substr(1, d.size() - 2);
        }
        Marked h(s, d, o ? "a" : "AbaB", o ? "aaBAb" : "AAbaaB");
        int A = exponent(d, 'a');
        auto S = generate(h, A, true), D = generate(h, A, false);
        int passed = 0;
        for (auto &c : D)
          if (!c.c)
            for (auto &v : S) {
              if (!v.w.empty() &&
                  (v.w.back() == ic(c.w[0]) || v.w.back() == c.w.back()))
                continue;
              if (v.w.empty() &&
                  ((c.w[0] | 32) != 'b' || (c.w.back() | 32) != 'b'))
                continue;
              if (check(h, sw(v.w), sw(c.w), -1)) {
                passed++;
              }
            }
        tested++;
        success += bool(passed);
      }
    cout << "{\"tested\":" << tested << ",\"passing\":" << success << "}\n";
    return 0;
  }
  if (argc == 2 && string(argv[1]) == "--control") {
    assert(work("a", "ab", 0, "aabAbaabABaBABAAAbaBaaBabABAbAB"));
    opposite_cutoff = 1;
    assert(work("a", "ab", 0, "aabAbaabABaBABAAAbaBaaBabABAbAB"));
    cout << "control passed\n";
    return 0;
  }
  if (argc == 4 && string(argv[1]) == "--refine") {
    opposite_cutoff = stoi(argv[2]);
    ifstream in(argv[3]);
    int orient;
    string w;
    while (in >> orient >> w) {
      string s, d = w;
      while (d.front() == ic(d.back())) {
        s += d.front();
        d = d.substr(1, d.size() - 2);
      }
      if (work(s, d, orient))
        cout << orient << " " << w << "\n";
    }
    return 0;
  }
  if (argc < 4)
    return 2;
  int n = stoi(argv[1]), orientation = stoi(argv[2]);
  if (argc == 6 &&
      (string(argv[4]) == "--prefix" || string(argv[4]) == "--shell")) {
    bool shell = string(argv[4]) == "--shell";
    int total = 0, pass = 0;
    ofstream out(argv[3]);
    visit_roots(n, argv[5], [&](string const &s, string const &d) {
      if (shell && int(s.size() + d.size()) != n)
        return;
      total++;
      if (work(s, d, orientation, "", shell ? (n + 1) / 2 : 0)) {
        pass++;
        out << s + d + inverse(s) << "\n";
      }
    });
    cout << "{\"fixed\":" << total << ",\"passing\":" << pass << "}\n";
    return 0;
  }
  vector<vector<string>> by(n + 1);
  by[0] = {""};
  for (int i = 1; i <= n; i++)
    for (auto &s : by[i - 1])
      for (char t : letters)
        if (s.empty() || s.back() != ic(t))
          by[i].push_back(s + t);
  vector<pair<string, string>> roots;
  for (int r = 1; r <= n; r++)
    for (int l = 0; l < r; l++)
      for (auto &s : by[l])
        for (auto &d : by[r - l]) {
          string w = s + d + inverse(s);
          if (d > inverse(d) || d[0] == ic(d.back()) || !reduced(w) ||
              num(w, 'a') < 2 || (w[0] | 32) != 'a' || (w.back() | 32) != 'a')
            continue;
          roots.push_back({s, d});
        }
  ofstream out(argv[3]);
  int pass = 0;
  int lo = argc > 4 ? stoi(argv[4]) : 0,
      hi = argc > 5 ? min(stoi(argv[5]), int(roots.size())) : roots.size();
#pragma omp parallel for schedule(dynamic) reduction(+ : pass)
  for (int i = lo; i < hi; i++)
    if (work(roots[i].first, roots[i].second, orientation)) {
      pass++;
#pragma omp critical
      out << roots[i].first << ":" << roots[i].second << "\n";
    }
  cout << "{\"radius\":" << n << ",\"orientation\":" << orientation
       << ",\"lo\":" << lo << ",\"hi\":" << hi << ",\"fixed\":" << hi - lo
       << ",\"passing\":" << pass << "}\n";
}

#endif
