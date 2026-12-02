// Generate right circuits directly. Recover the unknown left substitution
// from the prefix of its first excursion and check it by literal evaluation.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#include <omp.h>
using namespace std;
using U = uint64_t;
const string abc = "abAB";
string pword = "AbaBB", qword = "AAbaaBB";
char flip(char t) { return t ^ 32; }
int sg(char t) { return t < 'a' ? -1 : 1; }
string rev(string w) {
  reverse(w.begin(), w.end());
  for (auto &t : w)
    t = flip(t);
  return w;
}
void push(string &w, char t) {
  if (!w.empty() && w.back() == flip(t))
    w.pop_back();
  else
    w.push_back(t);
}
string clean(string const &s) {
  string v;
  for (char t : s)
    push(v, t);
  return v;
}
int expn(string const &s, char axis = 0) {
  int z = 0;
  for (char c : s)
    if (!axis || (c | 32) == axis)
      z += sg(c);
  return z;
}
int occn(string const &s, char axis) {
  int n = 0;
  for (char t : s)
    n += (t | 32) == axis;
  return n;
}
string pw(char c, int n) { return string(abs(n), n < 0 ? flip(c) : c); }
string image(string const &e, char u, string const &g) {
  string z, h = rev(g);
  for (char t : e) {
    if ((t | 32) == 'a')
      push(z, sg(t) > 0 ? u : flip(u));
    else
      for (char c : t == 'b' ? g : h)
        push(z, c);
  }
  return z;
}
int leading(string const &s, char c) {
  int z = 0;
  for (char t : s) {
    if ((t | 32) != c)
      break;
    z += sg(t);
  }
  return z;
}
struct Row {
  string stem, cycle;
};
struct Total {
  U eligible = 0, attempts = 0, hits = 0;
};
void left(string const &l, string const &r, string const &e, string const &y,
          int nt, int required, Total &res, ostream &out) {
  if (occn(l, 'a') < nt * abs(required))
    return;
  int beg = abs(leading(l, 'b'));
  char first = e[e.find_first_of("bB")];
  for (int i = 0; 4 * i + nt <= (int)l.size(); i++) {
    string s = l.substr(beg, i);
    for (int d = 1;
         4 * i + nt * d <= (int)l.size() && beg + i + d <= (int)l.size(); d++) {
      string cyc = l.substr(beg + i, d);
      if (first == 'B')
        cyc = rev(cyc);
      if (cyc.front() == flip(cyc.back()) || expn(cyc, 'a') != required)
        continue;
      string g = s + cyc + rev(s);
      if ((g.front() | 32) != 'a' || (g.back() | 32) != 'a' || clean(g) != g ||
          occn(g, 'a') < 2)
        continue;
      for (int delta : {-1, 1}) {
        int j = expn(y) + delta - expn(g);
        string h = image(e, 'b', g + pw('b', j));
        int k = leading(l, 'b') - leading(h, 'b');
        res.attempts++;
        if (clean(pw('b', k) + h + pw('b', -k)) != l)
          continue;
        string x = clean(pw('b', k) + g + pw('b', j - k));
        assert(image(e, 'b', x) == l && image(e, 'a', y) == r);
        res.hits++;
#pragma omp critical
        out << r << " " << x << " " << y << " " << e << "\n";
      }
    }
  }
}
struct Circuit {
  struct Edge {
    char sym, tag;
    int next;
  };
  vector<vector<Edge>> g;
  vector<int> dist;
  string r, e, y;
  int bound, c;
  Total total;
  ostream &out;
  void edge(int i, char t, int j, char f) {
    g[i].push_back({t, f, j});
    g[j].push_back({flip(t), f ? flip(f) : char(0), i});
  }
  Circuit(Row const &row, int n, ostream &o) : bound(n), out(o) {
    string s = row.stem, v = row.cycle;
    y = s + v + rev(s);
    c = expn(y, 'b');
    int k = s.size(), d = v.size();
    g.resize(k + d);
    edge(0, 'a', 0, 'a');
    for (int i = 0; i < k; i++)
      edge(i, s[i], i + 1, 0);
    for (int i = 0; i < d; i++)
      edge(k + i, v[i], k + (i + 1) % d, i + 1 == d ? 'b' : 0);
    dist.assign(g.size(), -1);
    dist[0] = 0;
    vector<int> q{0};
    for (size_t i = 0; i < q.size(); i++)
      for (auto a : g[q[i]])
        if (dist[a.next] < 0) {
          dist[a.next] = dist[q[i]] + 1;
          q.push_back(a.next);
        }
  }
  void walk(int at, int u, int t, int area, int nt) {
    int rest = bound - r.size();
    if (dist[at] > rest || abs(u) + abs(t) > rest)
      return;
    if (!rest) {
      if (at || u || t || abs(area) != 1 || nt < 4)
        return;
      total.eligible++;
      string l = clean(pword + r + rev(qword));
      // area(r)=c*area(e); area(l)=-A*area(e)=area(r)+1.
      left(l, r, e, y, nt, -c - area, total, out);
      return;
    }
    for (auto a : g[at]) {
      if (!r.empty() && r.back() == flip(a.sym))
        continue;
      r += a.sym;
      if (a.tag)
        e += a.tag;
      int du = a.tag && (a.tag | 32) == 'a' ? sg(a.tag) : 0;
      int dt = a.tag && (a.tag | 32) == 'b' ? sg(a.tag) : 0;
      walk(a.next, u + du, t + dt, area + u * dt, nt + abs(dt));
      if (a.tag)
        e.pop_back();
      r.pop_back();
    }
  }
};
vector<Row> rows(int n) {
  vector<string> words{""};
  for (size_t k = 0; k < words.size(); k++) {
    string s = words[k];
    if (4 * ((int)s.size() + 1) + 2 > n)
      continue;
    for (char c : abc)
      if (s.empty() || s.back() != flip(c))
        words.push_back(s + c);
  }
  vector<Row> ans;
  for (auto &s : words)
    for (auto &v : words) {
      if (v.empty() || 4 * (s.size() + v.size()) + 2 > unsigned(n) ||
          v.front() == flip(v.back()) || v > rev(v))
        continue;
      string y = s + v + rev(s);
      if (clean(y) != y || occn(y, 'b') < 2 || (y.front() | 32) != 'b' ||
          (y.back() | 32) != 'b')
        continue;
      ans.push_back({s, v});
    }
  return ans;
}
int main(int argc, char **argv) {
  if (argc == 2 && string(argv[1]) == "--control") {
    string e = "bbaBAB", x = "aabA", y = "baB", l = image(e, 'b', x),
           r = image(e, 'a', y);
    qword = clean(rev(l) + pword + r);
    ofstream sink("/dev/null");
    Circuit test({"b", "a"}, r.size(), sink);
    test.walk(0, 0, 0, 0, 0);
    assert(test.total.hits > 0);
    cout << "control " << test.total.hits << "\n";
    return 0;
  }
  if (argc < 3)
    return 2;
  int n = stoi(argv[1]);
  auto candidates = rows(n);
  ofstream out(argv[2]);
  vector<Total> z(candidates.size());
  int lo = argc > 3 ? stoi(argv[3]) : 0,
      hi = argc > 4 ? min(int(candidates.size()), stoi(argv[4]))
                    : candidates.size();
#pragma omp parallel for schedule(dynamic)
  for (int i = lo; i < hi; i++) {
    Circuit c(candidates[i], n, out);
    c.walk(0, 0, 0, 0, 0);
    z[i] = c.total;
  }
  U eligible = 0, attempts = 0, hits = 0;
  for (auto j : z) {
    eligible += j.eligible;
    attempts += j.attempts;
    hits += j.hits;
  }
  cout << "{\"length\":" << n << ",\"roots\":" << candidates.size()
       << ",\"lo\":" << lo << ",\"hi\":" << hi << ",\"circuits\":" << eligible
       << ",\"checks\":" << attempts << ",\"hits\":" << hits << "}\n";
}
