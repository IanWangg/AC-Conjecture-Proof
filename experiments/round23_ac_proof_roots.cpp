// Unbounded conjugator tests at bounded cyclic core-plus-stem lengths.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
#include <omp.h>
using namespace std;
using Z = int64_t;
const string alph = "abAB";
string P = "AbaBB", Q = "AAbaaBB";
char invc(char t) { return t ^ 32; }
string inv(string w) {
  reverse(w.begin(), w.end());
  for (char &t : w)
    t = invc(t);
  return w;
}
void app(string &w, char t) {
  if (!w.empty() && w.back() == invc(t))
    w.pop_back();
  else
    w += t;
}
string red(string w) {
  string r;
  for (char t : w)
    app(r, t);
  return r;
}
string poww(string w, int n) {
  if (n < 0)
    return poww(inv(w), -n);
  string r;
  while (n--)
    r = red(r + w);
  return r;
}
int ex(string const &w, char l = 0) {
  int z = 0;
  for (char t : w)
    if (!l || (t | 32) == l)
      z += t < 'a' ? -1 : 1;
  return z;
}
int cnt(string const &w, char l) {
  return count(w.begin(), w.end(), l) + count(w.begin(), w.end(), invc(l));
}
int lead(string const &w) {
  int z = 0;
  for (char t : w) {
    if ((t | 32) != 'a')
      break;
    z += t == 'a' ? 1 : -1;
  }
  return z;
}
string sub(string const &w, string const &a, string const &b) {
  string r;
  array<string, 4> v{a, b, inv(a), inv(b)};
  for (char c : w)
    for (char t : v[alph.find(c)])
      app(r, t);
  return r;
}
struct H2 {
  Z u = 0, t = 0, z = 0;
};
H2 prod(H2 a, H2 b) { return {a.u + b.u, a.t + b.t, a.z + b.z + a.u * b.t}; }
H2 hword(string const &w) {
  H2 a;
  for (char t : w) {
    H2 b;
    if ((t | 32) == 'a')
      b.u = t == 'a' ? 1 : -1;
    else
      b.t = t == 'b' ? 1 : -1;
    a = prod(a, b);
  }
  return a;
}
H2 hp(H2 a, Z n) {
  return {n * a.u, n * a.t, n * a.z + (n * (n - 1) / 2) * a.u * a.t};
}
struct Pair {
  H2 l, r;
  Z get(int i) const {
    switch (i) {
    case 0:
      return l.u;
    case 1:
      return l.t;
    case 2:
      return r.u;
    case 3:
      return r.t;
    case 4:
      return l.z;
    default:
      return r.z;
    }
  }
};
Pair mul(Pair a, Pair b) { return {prod(a.l, b.l), prod(a.r, b.r)}; }
Pair pw(Pair a, Z n) { return {hp(a.l, n), hp(a.r, n)}; }
bool member(vector<Pair> g, Pair y) {
  int n = g.size();
  for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++)
      g.push_back(mul(mul(g[i], g[j]), mul(pw(g[i], -1), pw(g[j], -1))));
  for (int k = 0; k < 6; k++) {
    int v = -1;
    for (int i = 0; i < (int)g.size(); i++)
      if (g[i].get(k)) {
        v = i;
        break;
      }
    if (v < 0) {
      if (y.get(k))
        return false;
      continue;
    }
    swap(g[v], g.back());
    for (int i = 0; i + 1 < (int)g.size(); i++) {
      while (g[i].get(k)) {
        Z q = g.back().get(k) / g[i].get(k);
        g.back() = mul(pw(g[i], -q), g.back());
        swap(g[i], g.back());
      }
    }
    Z d = g.back().get(k), a = y.get(k);
    if (a % d)
      return false;
    y = mul(pw(g.back(), -a / d), y);
    g.pop_back();
  }
  return true;
}
struct Node {
  array<int, 4> to, tag;
  Node() {
    to.fill(-1);
    tag.fill(0);
  }
};
struct Graph {
  vector<Node> g;
  string w;
  int first = 0, last = 0, ext = 0, total = 0;
  string p, q;
  int add() {
    g.emplace_back();
    return g.size() - 1;
  }
  void edge(int i, int t, int j, int val) {
    assert(g[i].to[t] < 0 && g[j].to[t ^ 2] < 0);
    g[i].to[t] = j;
    g[j].to[t ^ 2] = i;
    g[i].tag[t] = val;
    g[j].tag[t ^ 2] = -val;
  }
  pair<int, string> tail(string const &w) {
    int i = 0;
    string tag;
    for (char c : w) {
      int t = alph.find(c);
      if (g[i].to[t] < 0) {
        int j = add();
        edge(i, t, j, 0);
      }
      int v = g[i].tag[t];
      if (v)
        app(tag, "BA?ab"[2 + v]);
      i = g[i].to[t];
    }
    return {i, tag};
  }
  Graph(string s, string v, bool left) {
    w = s + v + inv(s);
    char stable = left ? 'b' : 'a';
    ext = ex(w, left ? 'a' : 'b');
    total = ex(w);
    add();
    edge(0, alph.find(stable), 0, 1);
    int i = 0;
    for (char t : s) {
      int j = add();
      edge(i, alph.find(t), j, 0);
      i = j;
    }
    int at = i;
    for (size_t k = 0; k < v.size(); k++) {
      int j = k + 1 == v.size() ? at : add();
      edge(i, alph.find(v[k]), j, k + 1 == v.size() ? 2 : 0);
      i = j;
    }
    if (left) {
      auto x = tail(P), y = tail(Q);
      first = x.first;
      last = y.first;
      p = x.second;
      q = y.second;
    }
  }
};
vector<Graph> all(int limit, bool left) {
  string stable = left ? "bB" : "aA";
  vector<vector<string>> words(limit + 1);
  words[0] = {""};
  for (int j = 1; j <= limit; j++)
    for (auto &w : words[j - 1])
      for (char c : alph)
        if (w.empty() || w.back() != invc(c))
          words[j].push_back(w + c);
  vector<Graph> out;
  for (int n = 1; n <= limit; n++)
    for (int i = 0; i < n; i++)
      for (auto &s : words[i])
        for (auto &v : words[n - i]) {
          if (v.front() == invc(v.back()) || v > inv(v))
            continue;
          string w = s + v + inv(s);
          if (stable.find(w.front()) != string::npos ||
              stable.find(w.back()) != string::npos || red(w) != w ||
              cnt(w, left ? 'a' : 'b') < 2)
            continue;
          out.emplace_back(s, v, left);
        }
  return out;
}
struct WordPair {
  string l, r;
};
struct Stats {
  Z box = 0, reached = 0, rank[4]{}, class2[4]{}, literal = 0, open = 0;
};
struct Visit {
  int x, y, parent, back, lt, rt;
};
void test(Graph const &h, Graph const &k, Stats &stats, ostream &out) {
  int signs[2], ns = 0;
  for (int eps : {-1, 1})
    if (abs(h.ext + eps * k.ext) == 1)
      signs[ns++] = eps;
  if (!ns)
    return;
  stats.box++;
  // The component usually dies at the first unmatched letter. A small
  // sparse queue avoids allocating the full product for these cases.
  const int max = 1200;
  Visit vis[max];
  int num = 1, end = -1;
  vis[0] = {h.first, 0, -1, -1, 0, 0};
  struct Cycle {
    int i, j, l, r;
  };
  Cycle cycles[8];
  int nr = 0;
  for (int i = 0; i < num; i++) {
    auto v = vis[i];
    if (v.x == h.last && !v.y)
      end = i;
    for (int t = 0; t < 4; t++) {
      if (t == v.back)
        continue;
      int x = h.g[v.x].to[t], y = k.g[v.y].to[t];
      if (x < 0 || y < 0)
        continue;
      int j = 0;
      while (j < num && (vis[j].x != x || vis[j].y != y))
        j++;
      int l = h.g[v.x].tag[t], r = k.g[v.y].tag[t];
      if (j == num) {
        assert(num < max);
        vis[num++] = {x, y, i, t ^ 2, l, r};
      } else if (j < i || (j == i && t < 2)) {
        assert(nr < 8);
        cycles[nr++] = {i, j, l, r};
      }
    }
  }
  if (end < 0)
    return;
  stats.reached++;
  assert(nr <= 2);
  stats.rank[nr]++;
  vector<WordPair> paths(num);
  auto tag = [](string x, int v) {
    if (v)
      app(x, "BA?ab"[2 + v]);
    return x;
  };
  for (int i = 1; i < num; i++) {
    auto p = paths[vis[i].parent];
    paths[i] = {tag(p.l, vis[i].lt), tag(p.r, vis[i].rt)};
  }
  WordPair base{red(h.p + paths[end].l + inv(h.q)), paths[end].r};
  Pair b{hword(base.l), hword(base.r)};
  vector<WordPair> loops;
  vector<Pair> gens;
  for (int i = 0; i < nr; i++) {
    auto c = cycles[i];
    auto x = paths[c.i], y = paths[c.j];
    WordPair w{red(h.p + tag(x.l, c.l) + inv(y.l) + inv(h.p)),
               red(tag(x.r, c.r) + inv(y.r))};
    loops.push_back(w);
    gens.push_back({hword(w.l), hword(w.r)});
  }
  bool any = false, open = false;
  for (int z = 0; z < ns; z++)
    for (int I : {-1, 1}) {
      int eps = signs[z];
      Pair target = mul(Pair{{0, 0, I}, {0, 0, I * eps}}, pw(b, -1));
      if (!member(gens, target))
        continue;
      any = true;
      int n = 0;
      bool determined = nr == 0;
      if (nr == 1) {
        auto a = gens[0];
        for (int j = 0; j < 6; j++)
          if (a.get(j)) {
            n = target.get(j) / a.get(j);
            determined = true;
            break;
          }
      }
      if (!determined) {
        open = true;
        continue;
      }
      string l = base.l, r = base.r;
      if (nr) {
        l = red(poww(loops[0].l, n) + l);
        r = red(poww(loops[0].r, n) + r);
      }
      if (cnt(l, 'b') < 4 || cnt(l, 'b') != cnt(r, 'b'))
        continue;
      for (int delta : {1, -1}) {
        int sum = h.total - eps * k.total - delta;
        string moved = sub(l, "a", poww("b", eps) + poww("a", sum));
        int p = lead(r) - lead(moved);
        if (red(poww("a", p) + moved + poww("a", -p)) != r)
          continue;
        string right = red(poww("a", p) + poww(k.w, eps) + poww("a", sum - p));
        assert(red(sub(l, "b", h.w) + Q) == red(P + sub(l, "a", right)));
#pragma omp critical
        out << "hit " << h.w << " " << right << " " << l << "\n";
        stats.literal++;
      }
    }
  if (any)
    stats.class2[nr]++;
  if (open) {
    stats.open++;
#pragma omp critical
    out << "open " << h.w << " " << k.w << " " << nr << "\n";
  }
}
#ifndef R23_ROOTS_LIBRARY
int main(int argc, char **argv) {
  if (argc < 4)
    return 2;
  auto h = all(stoi(argv[1]), true), k = all(stoi(argv[2]), false);
  ofstream out(argv[3]);
  int lo = argc > 4 ? stoi(argv[4]) : 0,
      hi = argc > 5 ? min(stoi(argv[5]), int(h.size())) : h.size();
  vector<Stats> rows(h.size());
#pragma omp parallel for schedule(dynamic, 4)
  for (int i = lo; i < hi; i++)
    for (auto const &g : k)
      test(h[i], g, rows[i], out);
  Stats s;
  for (auto r : rows) {
    s.box += r.box;
    s.reached += r.reached;
    s.literal += r.literal;
    s.open += r.open;
    for (int i = 0; i < 3; i++) {
      s.rank[i] += r.rank[i];
      s.class2[i] += r.class2[i];
    }
  }
  cout << "{\"left\":" << h.size() << ",\"right\":" << k.size()
       << ",\"lo\":" << lo << ",\"hi\":" << hi << ",\"pairs\":" << s.box
       << ",\"reached\":" << s.reached << ",\"rank\":[" << s.rank[0] << ","
       << s.rank[1] << "," << s.rank[2] << "],\"class2\":[" << s.class2[0]
       << "," << s.class2[1] << "," << s.class2[2] << "],\"hits\":" << s.literal
       << ",\"open\":" << s.open << "}\n";
}

#endif
