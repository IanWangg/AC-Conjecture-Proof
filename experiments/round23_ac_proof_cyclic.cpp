// Exhaust the shifted right middle word. For each word, recover every
// rank-two subgroup containing it and the distinguished basis letter.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cassert>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>
#include <omp.h>
using namespace std;
using U = uint64_t;
const string alpha = "abAB";
string P = "AbaBB", Q = "AAbaaBB";
char I(char c) { return c ^ 32; }
string inv(string s) {
  reverse(s.begin(), s.end());
  for (char &c : s)
    c = I(c);
  return s;
}
void append(string &s, char t) {
  if (!s.empty() && s.back() == I(t))
    s.pop_back();
  else
    s += t;
}
string red(const string &w) {
  string s;
  for (char t : w)
    append(s, t);
  return s;
}
int sign(char c) { return c < 'a' ? -1 : 1; }
int exponent(const string &w, char t = 0) {
  int n = 0;
  for (char c : w)
    if (!t || (c | 32) == t)
      n += sign(c);
  return n;
}
int area(const string &w) {
  int a = 0, r = 0;
  for (char c : w)
    if ((c | 32) == 'a')
      a += sign(c);
    else
      r += a * sign(c);
  return r;
}
int occ(const string &w, char t) {
  return count(w.begin(), w.end(), t) + count(w.begin(), w.end(), I(t));
}
string power(char t, int e) { return string(abs(e), e < 0 ? I(t) : t); }
string subst(const string &w, const string &u, const string &t) {
  string s;
  array<string, 4> m{u, t, inv(u), inv(t)};
  for (char c : w)
    for (char z : m[alpha.find(c)])
      append(s, z);
  return s;
}
struct Candidate {
  string word, pre;
};
struct Graph {
  int next[80][4], tag[80][4], n = 1;
  Graph() {
    for (auto &row : next)
      fill(begin(row), end(row), -1);
  }
  void edge(int i, char c, int j, int v) {
    int t = alpha.find(c);
    assert(next[i][t] < 0 && next[j][t ^ 2] < 0);
    next[i][t] = j;
    next[j][t ^ 2] = i;
    tag[i][t] = v;
    tag[j][t ^ 2] = -v;
  }
  string read(string const &w) {
    int i = 0;
    string r;
    for (char c : w) {
      int t = alpha.find(c);
      if (next[i][t] < 0)
        return "";
      int v = tag[i][t];
      if (v)
        append(r, v > 0 ? alpha[v - 1] : alpha[1 - v]);
      i = next[i][t];
    }
    return i == 0 ? r : "";
  }
};
vector<Candidate> catalogue(const string &w, char stable, int target) {
  vector<Candidate> out;
  set<string> tried;
  char other = stable == 'a' ? 'b' : 'a';
  if (occ(w, other) < 4 * abs(target))
    return out;
  size_t p = 0;
  while (p < w.size() && (w[p] | 32) == stable)
    p++;
  for (size_t e = p + 1; e <= w.size(); e++) {
    if ((w[e - 1] | 32) == stable || (e < w.size() && (w[e] | 32) != stable))
      continue;
    int i = p, j = e - 1;
    while (i < j && w[i] == I(w[j])) {
      i++;
      j--;
    }
    int n = j - i + 1;
    if (n <= 0)
      continue;
    string stem = w.substr(p, i - p), cyc = w.substr(i, n);
    for (int d = 1; d <= n; d++) {
      if (n % d)
        continue;
      bool ok = true;
      for (int k = d; k < n; k++)
        if (cyc[k] != cyc[k % d]) {
          ok = false;
          break;
        }
      if (!ok)
        continue;
      string v = cyc.substr(0, d);
      if (abs(exponent(v, other)) != abs(target))
        continue;
      if (inv(v) < v)
        v = inv(v);
      string z = stem + v + inv(stem);
      if (!tried.insert(z).second)
        continue;
      Graph g;
      g.edge(0, stable, 0, 1);
      int h = 0;
      for (char t : stem) {
        int k = g.n++;
        g.edge(h, t, k, 0);
        h = k;
      }
      int from = h;
      for (int k = 0; k < d; k++) {
        int to = k + 1 == d ? h : g.n++;
        g.edge(from, v[k], to, k + 1 == d ? 2 : 0);
        from = to;
      }
      string r = g.read(w);
      if (!r.empty() && !exponent(r, 'a') && !exponent(r, 'b') &&
          abs(area(r)) == 1 && occ(r, 'b') >= 4)
        out.push_back({z, r});
    }
  }
  return out;
}
int prefix(const string &w) {
  int p = 0;
  for (char c : w) {
    if ((c | 32) != 'a')
      break;
    p += sign(c);
  }
  return p;
}
struct Counts {
  U balanced = 0, area_ok = 0, both = 0, hits = 0;
};
void consider(string const &r, Counts &cnt, ostream &f) {
  cnt.balanced++;
  int rc = area(r);
  if (occ(r, 'b') < 4 * abs(rc))
    return;
  string l = red(P + r + inv(Q));
  int lc = rc + 1;
  if (occ(l, 'a') < 4 * abs(lc))
    return;
  cnt.area_ok++;
  auto right = catalogue(r, 'a', rc);
  if (right.empty())
    return;
  auto left = catalogue(l, 'b', lc);
  if (left.empty())
    return;
  cnt.both++;
  for (auto &x : left)
    for (auto &y : right) {
      if (occ(x.pre, 'b') != occ(y.pre, 'b'))
        continue;
      for (int eps : {1, -1})
        for (int delta : {1, -1}) {
          int v = exponent(x.word) - eps * exponent(y.word) - delta;
          string sub = power('b', eps) + power('a', v);
          string base = subst(x.pre, "a", sub);
          int p = prefix(y.pre) - prefix(base);
          if (red(power('a', p) + base + power('a', -p)) != y.pre)
            continue;
          string yr = red(power('a', p) + (eps == 1 ? y.word : inv(y.word)) +
                          power('a', v - p));
          assert(subst(x.pre, "b", x.word) == l && subst(x.pre, "a", yr) == r);
          cnt.hits++;
#pragma omp critical
          f << r << " " << x.word << " " << yr << " " << x.pre << "\n";
        }
    }
}
void rec(string &w, int a, int b, int n, Counts &c, ostream &f) {
  if ((int)w.size() == n) {
    if (!a && !b)
      consider(w, c, f);
    return;
  }
  for (char t : alpha) {
    if (!w.empty() && w.back() == I(t))
      continue;
    int i = a + ((t | 32) == 'a' ? sign(t) : 0),
        j = b + ((t | 32) == 'b' ? sign(t) : 0);
    if (abs(i) + abs(j) > n - (int)w.size() - 1)
      continue;
    w += t;
    rec(w, i, j, n, c, f);
    w.pop_back();
  }
}
int main(int argc, char **argv) {
  if (argc == 2 && string(argv[1]) == "--control") {
    string e = "bbaBAB", x = "aabA", y = "baB", l = subst(e, "b", x),
           r = subst(e, "a", y);
    Q = red(inv(l) + P + r);
    Counts c;
    ofstream sink("/dev/null");
    consider(r, c, sink);
    assert(c.hits > 0);
    cout << "control " << c.hits << "\n";
    return 0;
  }
  if (argc < 3)
    return 2;
  int n = stoi(argv[1]);
  assert(n >= 4 && n <= 40 && n % 2 == 0);
  ofstream f(argv[2]);
  vector<string> prefix{""};
  for (int d = 0; d < 4; d++) {
    vector<string> next;
    for (auto &w : prefix)
      for (char t : alpha)
        if (w.empty() || w.back() != I(t))
          next.push_back(w + t);
    prefix.swap(next);
  }
  vector<Counts> rows(prefix.size());
#pragma omp parallel for schedule(dynamic)
  for (int i = 0; i < (int)prefix.size(); i++)
    rec(prefix[i], exponent(prefix[i], 'a'), exponent(prefix[i], 'b'), n,
        rows[i], f);
  Counts c;
  for (auto r : rows) {
    c.balanced += r.balanced;
    c.area_ok += r.area_ok;
    c.both += r.both;
    c.hits += r.hits;
  }
  cout << "{\"length\":" << n << ",\"balanced\":" << c.balanced
       << ",\"area_ok\":" << c.area_ok << ",\"both\":" << c.both
       << ",\"hits\":" << c.hits << "}\n";
}
