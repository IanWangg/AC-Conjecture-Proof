// Enumerate the repeated words of the marked graph by its off-diagonal
// product components. Each is a tree or a tree with one circuit.
#include "round23_ac_proof_stream.hpp"
#define R23_ROOTS_LIBRARY
#include "round23_ac_proof_roots.cpp"
#include <unordered_map>
#include <unordered_set>
struct Edge {
  int j;
  char t;
};
struct Part {
  vector<int> vertices;
  int rank = 0;
};
struct Family {
  string a, v, b;
};
vector<Family> families(Graph const &h) {
  int n = h.g.size(), N = n * n;
  vector<vector<Edge>> g(N), tree(N);
  vector<int> seen(N), parent(N, -1);
  vector<char> tag(N);
  for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
      if (i != j)
        for (int t = 0; t < 4; t++) {
          int a = h.g[i].to[t], b = h.g[j].to[t];
          if (a >= 0 && b >= 0)
            g[i * n + j].push_back({a * n + b, alph[t]});
        }
  set<array<string, 3>> unique;
  for (int start = 0; start < N; start++)
    if (start / n != start % n && !seen[start]) {
      vector<int> q{start};
      seen[start] = true;
      int unused = -1, end = -1;
      char extra = 0;
      for (size_t k = 0; k < q.size(); k++) {
        int i = q[k];
        for (auto e : g[i]) {
          if (!seen[e.j]) {
            seen[e.j] = true;
            parent[e.j] = i;
            tag[e.j] = e.t;
            q.push_back(e.j);
            tree[i].push_back(e);
            tree[e.j].push_back({i, invc(e.t)});
          } else if (e.t < 'a' && !(parent[i] == e.j && tag[i] == invc(e.t)) &&
                     !(parent[e.j] == i && tag[e.j] == e.t)) {
            assert(unused < 0);
            unused = i;
            end = e.j;
            extra = e.t;
          }
        }
      }
      // All simple tree paths, rooted at their individual sources.
      map<pair<int, int>, string> path;
      for (int i : q) {
        vector<pair<int, int>> todo{{i, -1}};
        path[{i, i}] = "";
        for (size_t z = 0; z < todo.size(); z++) {
          auto [j, p] = todo[z];
          for (auto e : tree[j])
            if (e.j != p) {
              path[{i, e.j}] = path[{i, j}] + e.t;
              todo.push_back({e.j, j});
            }
        }
      }
      for (int i : q)
        for (int j : q)
          unique.insert({path[{i, j}], "", ""});
      if (unused < 0)
        continue;
      // A reduced path crossing the omitted edge always crosses it in
      // the same direction; the intervening tree path is forced.
      for (int k = 0; k < 2; k++) {
        string lap = string(1, extra) + path[{end, unused}];
        for (int i : q)
          for (int j : q) {
            string a = path[{i, unused}], b = string(1, extra) + path[{end, j}];
            if (red(a + b) == a + b)
              unique.insert({a + b, "", ""});
            if (red(a + lap + b) == a + lap + b)
              unique.insert({a, lap, b});
          }
        swap(unused, end);
        extra = invc(extra);
      }
    }
  vector<Family> ans;
  for (auto &r : unique)
    ans.push_back({r[0], r[1], r[2]});
  return ans;
}
string action(Graph const &g, string const &w) {
  string z;
  for (int i = 0; i < (int)g.g.size(); i++) {
    int j = i;
    for (char t : w) {
      j = g.g[j].to[alph.find(t)];
      if (j < 0)
        break;
    }
    z.push_back(char(1 + j));
  }
  return z;
}
string comp(string const &f, string const &g) {
  string h = f;
  for (char &c : h)
    c = c ? g[c - 1] : 0;
  return h;
}
int opposite_cutoff = -1, minimum_extreme = 2, required_charge = 1000000;
struct Rep {
  string w, map;
};
void unique_rep(unordered_map<string, Rep> &data, string const &w,
                string const &f) {
  string k = f;
  k += w.empty() ? '?' : w.front();
  k += w.empty() ? '?' : w.back();
  k += char(min(2, cnt(w, 'b')));
  auto it = data.find(k);
  if (it == data.end() || w.size() > it->second.w.size())
    data[k] = {w, f};
}
bool solve(Graph const &h, int &nwords, int &ncores) {
  auto fam = families(h);
  unordered_map<string, Rep> stems;
  map<int, unordered_map<string, Rep>> cores;
  auto record = [&](string const &w, string const &f, bool S, bool D) {
    if (S && (w.empty() || (w.front() | 32) == 'b'))
      unique_rep(stems, w, f);
    if (D && !w.empty() && w.front() != invc(w.back()) &&
        abs(h.ext + ex(w, 'b')) == 1 &&
        (required_charge == 1000000 || required_charge == ex(w, 'b')))
      unique_rep(cores[ex(w, 'b')], w, f);
  };
  for (auto &r : fam) {
    if (r.v.empty()) {
      record(r.a, action(h, r.a), true, true);
      continue;
    }
    int slope = ex(r.v, 'b'), off = ex(r.a + r.b, 'b');
    auto a = action(h, r.a), b = action(h, r.b), v = action(h, r.v), f = v;
    unordered_set<string> seen;
    for (int k = 1;; k++, f = comp(f, v)) {
      string state = f;
      state += char(min<int>(opposite_cutoff + 1,
                             r.a.size() + r.b.size() + k * r.v.size()));
      if (!seen.insert(state).second)
        break;
      string w = r.a + poww(r.v, k) + r.b;
      record(w, comp(comp(a, f), b), true, !slope);
    }
    if (slope)
      for (int goal : {1 - h.ext, -1 - h.ext}) {
        int nom = goal - off;
        if (nom % slope || nom / slope < 1)
          continue;
        string w = r.a + poww(r.v, nom / slope) + r.b;
        record(w, action(h, w), false, true);
      }
  }
  nwords = stems.size();
  ncores = 0;
  for (auto &kv : cores)
    ncores += kv.second.size();
  // Reachability with the exact right Heisenberg target. The left
  // abelianization is injective and its area follows by determinant.
  int n = h.g.size();
  for (auto &[C, ds] : cores)
    for (auto &[ki, d] : ds)
      for (auto &[kj, s] : stems) {
        if (int(s.w.size() + d.w.size()) <= opposite_cutoff)
          continue;
        if (!s.w.empty() &&
            (s.w.back() == invc(d.w.front()) || s.w.back() == d.w.back()))
          continue;
        if (s.w.empty() &&
            ((d.w.front() | 32) != 'b' || (d.w.back() | 32) != 'b' ||
             cnt(d.w, 'b') < minimum_extreme))
          continue;
        struct Arc {
          int j;
          H2 g;
        };
        vector<vector<Arc>> adj(2 * n);
        auto edge = [&](int i, int j, H2 a) {
          adj[i].push_back({j, a});
          adj[j].push_back({i, hp(a, -1)});
        };
        for (int i = 0; i < n; i++) {
          if (h.g[i].to[0] >= 0)
            edge(i, h.g[i].to[0], {1, 0, 0});
          if (s.map[i])
            edge(i, n + s.map[i] - 1, {});
          if (d.map[i])
            edge(n + i, n + d.map[i] - 1, {0, 1, 0});
        }
        vector<int> visit(2 * n), q{h.first};
        visit[h.first] = 1;
        vector<H2> val(2 * n), loops;
        for (size_t k = 0; k < q.size(); k++)
          for (auto e : adj[q[k]]) {
            H2 a = prod(val[q[k]], e.g);
            if (!visit[e.j]) {
              val[e.j] = a;
              visit[e.j] = 1;
              q.push_back(e.j);
            } else {
              auto c = prod(a, hp(val[e.j], -1));
              if (c.u || c.t || c.z)
                loops.push_back(c);
            }
          }
        if (!visit[h.last])
          continue;
        vector<Pair> gens;
        for (auto a : loops)
          gens.push_back({a, {}});
        // Here the actual sign of the right core is enumerated; the common
        // area is -(A+C)^(-1). It is +/-1.
        H2 t = prod(H2{0, 0, -(h.ext + C)}, hp(val[h.last], -1));
        if (member(gens, {t, {}}))
          return true;
      }
  return false;
}
// In a solution with this wing shortest, either opposite stem or core
// has length at least ceil(radius/2) and has two distinct lifts.
bool two_reads(Graph const &h, int depth) {
  auto go = [&](auto &&go, int x, int y, int avoid, int remaining) -> bool {
    if (!remaining)
      return true;
    for (int t = 0; t < 4; t++)
      if (t != avoid && h.g[x].to[t] >= 0 && h.g[y].to[t] >= 0)
        if (go(go, h.g[x].to[t], h.g[y].to[t], t ^ 2, remaining - 1))
          return true;
    return false;
  };
  for (int i = 0; i < (int)h.g.size(); i++)
    for (int j = 0; j < i; j++)
      if (go(go, i, j, -1, depth))
        return true;
  return false;
}
int main(int argc, char **argv) {
  if (argc == 2 && string(argv[1]) == "--compressed") {
    required_charge = 0;
    minimum_extreme = 1;
    int tested = 0, passing = 0;
    for (string word : {"abaBA", "aBabA", "AbaBa", "ABaba"})
      for (int o : {0, 1}) {
        string s, d = word;
        while (d.front() == invc(d.back())) {
          s += d.front();
          d = d.substr(1, d.size() - 2);
        }
        P = o ? "a" : "AbaB";
        Q = o ? "aaBAb" : "AAbaaB";
        Graph h(s, d, true);
        int n, c;
        passing += solve(h, n, c);
        tested++;
      }
    cout << "{\"tested\":" << tested << ",\"passing\":" << passing << "}\n";
    return 0;
  }
  if (argc == 2 && string(argv[1]) == "--control") {
    string e = "bbaBAB", x = "aabA", y = "baB", l = sub(e, "b", x),
           r = sub(e, "a", y);
    Q = red(inv(l) + P + r);
    Graph h("a", "ab", true);
    int s, d;
    assert(solve(h, s, d));
    opposite_cutoff = 1;
    assert(solve(h, s, d));
    cout << "control passed\n";
    return 0;
  }
  if (argc == 4 && string(argv[1]) == "--refine") {
    opposite_cutoff = stoi(argv[2]);
    ifstream in(argv[3]);
    int orient;
    string word;
    while (in >> orient >> word) {
      P = orient ? "aaBAb" : "AbaBB";
      Q = orient ? "aaBBAbb" : "AAbaaBB";
      string s, d = word;
      while (d.front() == invc(d.back())) {
        s += d.front();
        d = d.substr(1, d.size() - 2);
      }
      Graph h(s, d, true);
      int ns, nd;
      if (solve(h, ns, nd))
        cout << orient << " " << word << "\n";
    }
    return 0;
  }
  if (argc < 4)
    return 2;
  int n = stoi(argv[1]);
  if (stoi(argv[2])) {
    P = "aaBAb";
    Q = "aaBBAbb";
  }
  if (argc == 6 &&
      (string(argv[4]) == "--prefix" || string(argv[4]) == "--shell")) {
    bool shell = string(argv[4]) == "--shell";
    string prefix = argv[5];
    ofstream out(argv[3]);
    int total = 0, pass = 0;
    int maxS = 0, maxD = 0;
    visit_roots(n, prefix, [&](string const &s, string const &d) {
      if (shell && int(s.size() + d.size()) != n)
        return;
      Graph h(s, d, true);
      int nv, nc;
      total++;
      if (shell && !two_reads(h, (n + 1) / 2))
        return;
      if (solve(h, nv, nc)) {
        pass++;
        out << h.w << "\n";
      }
      maxS = max(maxS, nv);
      maxD = max(maxD, nc);
    });
    cout << "{\"fixed\":" << total << ",\"passing\":" << pass
         << ",\"max_stems\":" << maxS << ",\"max_cores\":" << maxD << "}\n";
    return 0;
  }
  auto h = all(n, true);
  ofstream out(argv[3]);
  int eligible = 0, pass = 0, maxS = 0, maxD = 0;
  int lo = argc > 4 ? stoi(argv[4]) : 0,
      hi = argc > 5 ? min(stoi(argv[5]), int(h.size())) : h.size();
#pragma omp parallel for schedule(dynamic) reduction(+ : eligible, pass)       \
    reduction(max : maxS, maxD)
  for (int i = lo; i < hi; i++) {
    auto &g = h[i];
    eligible++;
    int s, d;
    if (solve(g, s, d)) {
      pass++;
#pragma omp critical
      out << g.w << "\n";
    }
    maxS = max(maxS, s);
    maxD = max(maxD, d);
  }
  cout << "{\"radius\":" << n << ",\"orientation\":" << argv[2]
       << ",\"lo\":" << lo << ",\"hi\":" << hi << ",\"eligible\":" << eligible
       << ",\"passing\":" << pass << ",\"max_stems\":" << maxS
       << ",\"max_cores\":" << maxD << "}\n";
}
