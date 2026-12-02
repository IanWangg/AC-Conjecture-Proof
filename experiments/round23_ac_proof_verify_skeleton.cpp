// Independent subgroup folding, left extensions of reverse maps, and literal
// fiber products with integral right Heisenberg membership.
#define R23_ROOTS_LIBRARY
#include "round23_ac_proof_roots.cpp"
#include <unordered_set>
#include <unordered_map>
struct Fixed {
  vector<array<int, 4>> g;
  int p, q;
  int vertex() {
    g.push_back({-1, -1, -1, -1});
    return g.size() - 1;
  }
  int tail(string const &w) {
    int i = 0;
    for (char c : w) {
      int t = alph.find(c);
      if (g[i][t] < 0) {
        int j = vertex();
        g[i][t] = j;
        g[j][t ^ 2] = i;
      }
      i = g[i][t];
    }
    return i;
  }
  Fixed(string pattern, vector<int> const &gaps, int d, int orientation,
        string custom = "") {
    vector<string> loops{"b"};
    string w;
    for (size_t i = 0; i < pattern.size(); i++) {
      w += pattern[i] == '+' ? 'a' : 'A';
      if (i < gaps.size()) {
        loops.push_back(w + string(d, 'b') + inv(w));
        w += string(gaps[i], 'b');
      }
    }
    loops.push_back(w);
    vector<array<int, 3>> edges;
    int nv = 1;
    for (auto u : loops) {
      int x = 0;
      for (size_t k = 0; k < u.size(); k++) {
        int y = k + 1 == u.size() ? 0 : nv++, t = alph.find(u[k]);
        edges.push_back({x, t, y});
        edges.push_back({y, t ^ 2, x});
        x = y;
      }
    }
    // Relabel all endpoints directly after a fold.
    while (true) {
      map<pair<int, int>, int> dest;
      int i = -1, j = -1;
      for (auto [x, t, y] : edges) {
        auto [it, ok] = dest.emplace(make_pair(x, t), y);
        if (!ok && it->second != y) {
          i = max(y, it->second);
          j = min(y, it->second);
          break;
        }
      }
      if (i < 0)
        break;
      for (auto &e : edges) {
        if (e[0] == i)
          e[0] = j;
        if (e[2] == i)
          e[2] = j;
      }
    }
    map<int, int> idx{{0, vertex()}};
    for (auto e : edges)
      for (int i : {e[0], e[2]})
        if (!idx.count(i))
          idx[i] = vertex();
    for (auto [x, t, y] : edges)
      g[idx[x]][t] = idx[y];
    p = tail(orientation ? "aaBAb" : "AbaBB");
    q = tail(custom.empty() ? (orientation ? "aaBBAbb" : "AAbaaBB") : custom);
  }
};
int axial_mod = 1;
bool exact_counts = false;
// Two-sheeted parity cover of the fixed graph. The selected positive
// edge changes sheet. Since the actual left word is in the derived
// subgroup of the fixed graph, both marked paths start on sheet zero.
void parity_cover(Fixed &h, int chord, int o) {
  auto base = h.g;
  int n = base.size();
  vector<int> seen(n);
  vector<int> todo{0};
  seen[0] = 1;
  set<pair<int, int>> tree;
  for (size_t i = 0; i < todo.size(); i++)
    for (int t = 0; t < 4; t++) {
      int x = todo[i], y = base[x][t];
      if (y < 0 || seen[y])
        continue;
      tree.emplace(t < 2 ? x : y, t % 2);
      seen[y] = 1;
      todo.push_back(y);
    }
  vector<pair<int, int>> outside;
  for (int i = 0; i < n; i++)
    for (int t = 0; t < 2; t++)
      if (base[i][t] >= 0 && !tree.count({i, t}))
        outside.emplace_back(i, t);
  assert(chord >= 0 && chord < (int)outside.size());
  auto [x, t0] = outside[chord];
  h.g.resize(2 * n);
  for (int k = 0; k < 2; k++)
    for (int i = 0; i < n; i++)
      for (int t = 0; t < 4; t++) {
        int j = base[i][t];
        bool flip = t < 2 ? (i == x && t == t0) : (j == x && (t ^ 2) == t0);
        h.g[i + k * n][t] = j < 0 ? -1 : j + (k ^ int(flip)) * n;
      }
  auto mark = [&](string const &w) {
    int i = 0;
    for (char c : w) {
      i = h.g[i][string("abAB").find(c)];
      assert(i >= 0);
    }
    return i;
  };
  h.p = mark(o ? "aaBAb" : "AbaBB");
  h.q = mark(o ? "aaBBAbb" : "AAbaaBB");
}
bool projection_mode = false;
int distribution = 0;
int rotate_mask(int x, int r) {
  int n = distribution, mask = (1 << n) - 1;
  return ((x << r) | (x >> (n - r))) & mask;
}

set<string> projected;
string quotient(string const &w) {
  // Normal form in Z * (Z/6), as alternating exponent syllables.
  vector<pair<int, int>> z;
  for (char c : w) {
    int t = (c | 32) == 'b', v = c < 'a' ? -1 : 1;
    if (!z.empty() && z.back().first == t) {
      v += z.back().second;
      z.pop_back();
    }
    if (t)
      v = (v % 6 + 6) % 6;
    if (v)
      z.emplace_back(t, v);
  }
  string r;
  for (auto [t, v] : z)
    r += string(abs(v), t ? 'b' : (v > 0 ? 'a' : 'A'));
  return r;
}
struct State {
  string back, w;
  int charge, number;
  bool pure;
  int pos = 0, neg = 0, odd = 0, flux = 0;
  bool ambiguous = false;
  vector<int> masks;
  uint64_t pset = 0, qset = 0, ports = 0;
};
vector<State> language(Fixed const &h, int A, int minext, int modulo,
                       bool stem) {
  int n = h.g.size();
  string id(n, 0);
  for (int i = 0; i < n; i++)
    id[i] = char(1 + i);
  vector<State> q{{id, "", 0, 0, true}}, allowed;
  unordered_map<string, int> known;
  vector<vector<int>> next(1);
  vector<int> bad;
  unordered_map<string, int> loc;
  loc[""] = 0;
  if (stem)
    allowed = q;
  for (size_t i = 0; i < q.size(); i++) {
    auto z = q[i];
    for (int t = 0; t < 4; t++) {
      char c = alph[t];
      if (!z.w.empty() && z.w[0] == invc(c))
        continue;
      string b(n, 0);
      int rank = 0;
      for (int y = 0; y < n; y++)
        if (z.back[y]) {
          int x = h.g[(unsigned char)z.back[y] - 1][t ^ 2];
          if (x >= 0) {
            b[y] = 1 + x;
            rank++;
          }
        }
      if (rank < 2)
        continue;
      int count = min(minext, z.number + (t % 2));
      bool pure = z.pure && t % 2;
      int ch = stem ? 0 : (z.charge + modulo + (t == 1) - (t == 3)) % modulo;
      int cap = stem || !exact_counts ? 0 : abs(A) + 2;
      int pos = min(cap, z.pos + (c == 'b')),
          neg = min(cap, z.neg + (c == 'B'));
      int odd = axial_mod > 1 ? (z.odd ^ int(t % 2 == 0)) : 0;
      int flux =
          ((t % 2 ? z.flux : -z.flux) + (t == 1) - (t == 3) + axial_mod) %
          axial_mod;
      string key = b + c + (z.w.empty() ? c : z.w.back()) + char(count) +
                   char(ch) + char(pure) + char(pos) + char(neg) + char(odd) +
                   char(flux);
      auto [at, fresh] = known.emplace(key, q.size());
      int dest = at->second;
      if (projection_mode || distribution) {
        next[i].push_back(4 * dest + t);
        if (projection_mode && !fresh &&
            quotient(c + z.w) != quotient(q[dest].w))
          bad.push_back(dest);
      }
      if (!fresh)
        continue;
      State v{b, c + z.w, ch, count, pure, pos, neg, odd, flux};
      q.push_back(v);
      if (projection_mode || distribution) {
        next.emplace_back();
        loc[v.w] = dest;
      }
      if (stem) {
        if (t % 2)
          allowed.push_back(v);
      } else if (c != invc(v.w.back()) &&
                 (ch == (4 * modulo + 1 - A) % modulo ||
                  ch == (4 * modulo - 1 - A) % modulo))
        allowed.push_back(v);
    }
  }
  if (projection_mode) {
    vector<bool> amb(q.size());
    for (int i : bad)
      amb[i] = true;
    for (size_t k = 0; k < bad.size(); k++)
      for (int z : next[bad[k]]) {
        int j = z / 4;
        if (!amb[j]) {
          amb[j] = true;
          bad.push_back(j);
        }
      }
    for (auto &v : allowed)
      v.ambiguous = amb[loc.at(v.w)];
  }
  if (distribution) {
    int n = distribution, M = 1 << n, order = n * M;
    vector<unsigned char> seen(size_t(q.size()) * order);
    vector<int> walk{0};
    seen[0] = 1;
    for (size_t j = 0; j < walk.size(); j++) {
      int id = walk[j] / order, flux = walk[j] % M, phase = walk[j] % order / M;
      for (int e : next[id]) {
        int t = e % 4, shift = t == 0 ? 1 : t == 2 ? n - 1 : 0;
        int value = rotate_mask(flux, shift) ^ (t % 2);
        int k = e / 4 * order + (phase + shift) % n * M + value;
        if (!seen[k]) {
          seen[k] = 1;
          walk.push_back(k);
        }
      }
    }
    for (auto &v : allowed) {
      int off = order * loc.at(v.w);
      for (int i = 0; i < order; i++)
        if (seen[off + i])
          v.masks.push_back(i);
    }
  }
  return allowed;
}
bool test_pair(Fixed const &h, Graph const &k, int area) {
  int n = k.g.size();
  vector<int> seen(h.g.size() * n, -1), q{h.p * n}, skip{-1};
  vector<H2> paths(1);
  vector<Pair> cycles;
  seen[q[0]] = 0;
  for (size_t at = 0; at < q.size(); at++) {
    int i = q[at] / n, j = q[at] % n;
    for (int t = 0; t < 4; t++) {
      if (t == skip[at])
        continue;
      int x = h.g[i][t], y = k.g[j].to[t];
      if (x < 0 || y < 0)
        continue;
      int v = k.g[j].tag[t];
      H2 z =
          prod(paths[at], H2{abs(v) == 1 ? v : 0, abs(v) == 2 ? v / 2 : 0, 0});
      int dest = x * n + y, b = seen[dest];
      if (b < 0) {
        seen[dest] = q.size();
        q.push_back(dest);
        paths.push_back(z);
        skip.push_back(t ^ 2);
      } else if (b < (int)at || (b == (int)at && t < 2)) {
        H2 a = prod(z, hp(paths[b], -1));
        if (a.u || a.t || a.z)
          cycles.push_back({a, {}});
      }
    }
  }
  int end = seen[h.q * n];
  return end >= 0 &&
         member(cycles, {prod(H2{0, 0, area}, hp(paths[end], -1)), {}});
}
bool solve(Fixed const &h, int A, int C, int modulus, int m, string &example) {
  if (h.g.size() == 1) {
    example = "full";
    return true;
  }
  auto stems = language(h, A, m, modulus, true),
       cycles = language(h, A, m, modulus, false);
  if (h.g.size() <= 64) {
    auto component = [&](int start) {
      uint64_t m = uint64_t(1) << start;
      vector<int> next{start};
      for (size_t i = 0; i < next.size(); i++)
        for (int t : {0, 2}) {
          int j = h.g[next[i]][t];
          if (j >= 0 && !(m >> j & 1)) {
            m |= uint64_t(1) << j;
            next.push_back(j);
          }
        }
      return m;
    };
    auto Pline = component(h.p), Qline = component(h.q);
    for (auto &s : stems)
      for (int j = 0; j < (int)s.back.size(); j++)
        if (s.back[j]) {
          int i = (unsigned char)s.back[j] - 1;
          if ((Pline >> i) & 1)
            s.pset |= uint64_t(1) << j;
          if ((Qline >> i) & 1)
            s.qset |= uint64_t(1) << j;
        }
    for (auto &d : cycles)
      for (int j = 0; j < (int)d.back.size(); j++)
        if (d.back[j])
          d.ports |= (uint64_t(1) << j) |
                     (uint64_t(1) << ((unsigned char)d.back[j] - 1));
  }
  for (auto &d : cycles) {
    if (d.charge != (4 * modulus + C) % modulus)
      continue;
    if (exact_counts) {
      int cap = abs(A) + 2;
      if (d.pos < cap && C + d.neg > d.pos)
        continue;
      if (d.neg < cap && C + d.neg < d.pos)
        continue;
    }
    if (d.pure &&
        (C == 0 || abs(C) > 2 || d.w != string(abs(C), C < 0 ? 'B' : 'b')))
      continue;
    for (auto &s : stems) {
      if (h.g.size() <= 64 && (!(s.pset & d.ports) || !(s.qset & d.ports)))
        continue;
      if (2 * s.number + d.number < m)
        continue;
      if (axial_mod > 1) {
        int value = (s.odd ? -1 : 1) * d.flux + (d.odd ? 2 * s.flux : 0);
        int val = (value + 2 * axial_mod) % axial_mod;
        if (val != 1 && val != axial_mod - 1)
          continue;
      }
      if (s.w.empty()) {
        if ((d.w[0] | 32) != 'b' || (d.w.back() | 32) != 'b')
          continue;
      } else if (s.w.back() == invc(d.w[0]) || s.w.back() == d.w.back())
        continue;
      Graph k(s.w, d.w, false);
      if (test_pair(h, k, -(A + C))) {
        if (distribution) {
          int n = distribution, M = 1 << n;
          bool ok = false;
          for (int x : s.masks) {
            for (int y : d.masks) {
              int u = x % M,
                  mask = u ^ rotate_mask(u, y / M) ^ rotate_mask(y % M, x / M);
              if ((abs(A) / n) % 2)
                mask ^= M - 1;
              if (mask && !(mask & (mask - 1))) {
                ok = true;
                break;
              }
            }
            if (ok)
              break;
          }
          if (!ok)
            continue;
        }
        if (!projection_mode) {
          example = s.w + ":" + d.w;
          return true;
        }
        assert(!s.ambiguous && !d.ambiguous);
        string u = quotient(s.w + d.w + inv(s.w));
        while (!u.empty() && (u.front() | 32) == 'a')
          u.erase(0, 1);
        while (!u.empty() && (u.back() | 32) == 'a')
          u.pop_back();
        projected.insert(u);
      }
    }
  }
  if (projection_mode && !projected.empty()) {
    for (auto const &w : projected) {
      if (!example.empty())
        example += ",";
      example += w;
    }
    return true;
  }
  return false;
}
int main(int argc, char **argv) {
  if (argc == 2 && string(argv[1]) == "--keys") {
    string pat;
    int d, code, o;
    while (cin >> pat >> d >> code >> o) {
      vector<int> gaps(pat.size() - 1);
      for (int &i : gaps) {
        i = code % d;
        code /= d;
      }
      assert(!code);
      Fixed h(pat, gaps, d, o);
      vector<int> order{h.p}, loc(h.g.size(), -1);
      loc[h.p] = 0;
      for (size_t j = 0; j < order.size(); j++) {
        for (int t = 0; t < 4; t++) {
          int v = h.g[order[j]][t];
          if (v >= 0 && loc[v] < 0) {
            loc[v] = order.size();
            order.push_back(v);
          }
          cout << (v < 0 ? 0 : loc[v] + 1) << ",";
        }
      }
      assert(order.size() == h.g.size());
      cout << "/" << loc[h.q] << "\n";
    }
    return 0;
  }

  if (argc == 2 && string(argv[1]) == "--control") {
    Fixed h("++-", {0, 1}, 4, 0, "aabAbaabABaBABAAAbaBaaBabABAbAB");
    string v;
    assert(solve(h, 1, 0, 11, 2, v));
    cout << "control passed\n";
    return 0;
  }
  if (argc < 6)
    return 2;
  string pat = argv[1];
  int d = stoi(argv[2]), code = stoi(argv[3]), o = stoi(argv[4]),
      n = stoi(argv[5]), mod = argc > 6 ? stoi(argv[6]) : 11;
  exact_counts = argc > 7;
  int A =
      count(pat.begin(), pat.end(), '+') - count(pat.begin(), pat.end(), '-');
  if (argc > 7 && string(argv[7]).rfind("axis", 0) == 0) {
    assert(A % 2 == 0);
    axial_mod = stoi(string(argv[7]).substr(4));
  }
  if (argc > 7 && string(argv[7]) == "distribution") {
    distribution = abs(A) == 8 || A == 0 ? 4 : abs(A);
    assert(distribution == 2 || distribution == 4 || distribution == 6);
  }
  projection_mode = argc > 7 && string(argv[7]) == "projection";
  if (projection_mode)
    axial_mod = 6;
  vector<int> gaps(pat.size() - 1);
  int z = code;
  for (int &i : gaps) {
    i = z % d;
    z /= d;
  }
  assert(!z);
  string custom = argc > 8 && string(argv[8]).rfind("custom=", 0) == 0
                      ? string(argv[8]).substr(7)
                      : "";
  Fixed h(pat, gaps, d, o, custom);
  if (argc > 8 && custom.empty()) {
    assert(h.g.size() > 1);
    parity_cover(h, stoi(argv[8]), o);
  }
  cout << "{\"signs\":\"" << pat << "\",\"period\":" << d
       << ",\"residue\":" << code << ",\"orientation\":" << o
       << ",\"vertices\":" << h.g.size() << ",\"passing\":[";
  bool first = true;
  for (int C : {1 - A, -1 - A}) {
    projected.clear();
    string s;
    if (solve(h, A, C, mod, n, s)) {
      if (!first)
        cout << ",";
      first = false;
      cout << "[" << C << ",\"" << s << "\"]";
    }
  }
  cout << "]}\n";
}
