#define R23_SKELETON_LIBRARY
#include "round23_ac_proof_verify_periods.cpp"

struct Over {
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
  int path(int i, string w) {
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
  Over(string signs, vector<int> gaps, int d, int o, string custom = "") {
    // Make the signed a-edges, the distinguished b-loop and a b-ring
    // for each interior gap; fold any coincident oriented edges.
    struct Arc {
      int i, j, t;
    };
    vector<Arc> arcs{{0, 0, 1}};
    int n = 1, at = 0;
    for (int k = 0; k < (int)signs.size(); k++) {
      int target = k + 1 == (int)signs.size() ? 0 : n;
      arcs.push_back({at, target, signs[k] == '+' ? 0 : 2});
      if (target) {
        for (int j = 0; j < d; j++)
          arcs.push_back({n + j, n + (j + 1) % d, 1});
        at = n + gaps[k];
        n += d;
      }
    }
    vector<int> par(n);
    for (int j = 0; j < n; j++)
      par[j] = j;
    auto root = [&](int i) {
      while (i != par[i])
        i = par[i];
      return i;
    };
    bool changed = true;
    while (changed) {
      changed = false;
      map<pair<int, int>, int> out;
      auto merge = [&](int x, int t, int y) {
        auto [pos, newkey] = out.emplace(make_pair(root(x), t), root(y));
        if (!newkey && root(pos->second) != root(y)) {
          par[root(y)] = root(pos->second);
          changed = true;
        }
      };
      for (auto e : arcs) {
        merge(e.i, e.t, e.j);
        merge(e.j, e.t ^ 2, e.i);
      }
    }
    map<int, int> ord;
    for (int i = 0; i < n; i++)
      if (!ord.count(root(i)))
        ord[root(i)] = vertex();
    for (auto e : arcs) {
      int i = ord[root(e.i)], j = ord[root(e.j)];
      if (tr[i][e.t] < 0)
        add(i, e.t, j);
      else
        assert(tr[i][e.t] == j);
    }
    p = path(0, o ? "aaBAb" : "AbaBB");
    q = path(0, custom.empty() ? (o ? "aaBBAbb" : "AAbaaBB") : custom);
  }
  Over(int d, int r, int o) {
    for (int i = 0; i <= d; i++)
      vertex();
    add(0, 1, 0);
    for (int j = 0; j < d; j++)
      add(1 + j, 1, 1 + (j + 1) % d);
    add(0, 0, 1);
    add(1 + r, 0, 0);
    p = path(0, o ? "aaBAb" : "AbaBB");
    q = path(0, o ? "aaBBAbb" : "AAbaaBB");
  }
};
int axial_mod = 1;
bool exact_counts = false;
// Two-sheeted parity cover of the fixed graph. The selected positive
// edge changes sheet. Since the actual left word is in the derived
// subgroup of the fixed graph, both marked paths start on sheet zero.
void parity_cover(Over &h, int chord, int o) {
  auto base = h.tr;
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
  h.tr.resize(2 * n);
  for (int k = 0; k < 2; k++)
    for (int i = 0; i < n; i++)
      for (int t = 0; t < 4; t++) {
        int j = base[i][t];
        bool flip = t < 2 ? (i == x && t == t0) : (j == x && (t ^ 2) == t0);
        h.tr[i + k * n][t] = j < 0 ? -1 : j + (k ^ int(flip)) * n;
      }
  auto mark = [&](string const &w) {
    int i = 0;
    for (char c : w) {
      i = h.tr[i][string("abAB").find(c)];
      assert(i >= 0);
    }
    return i;
  };
  h.p = mark(o ? "aaBAb" : "AbaBB");
  h.q = mark(o ? "aaBBAbb" : "AAbaaBB");
}
struct Word {
  string m, w;
  int c, k, plus = 0, minus = 0, phase = 0, flux = 0;
  string reverse;
  uint64_t start = 0, end = 0, incident = 0;
};
vector<Word> gen(Over const &h, int mod, bool stem, int A, int minext) {
  int n = h.tr.size();
  string id(n, 0);
  for (int i = 0; i < n; i++)
    id[i] = i + 1;
  vector<Word> todo{{id, "", 0, 0}}, out;
  unordered_set<string> seen;
  if (stem)
    out = todo;
  for (size_t j = 0; j < todo.size(); j++) {
    auto z = todo[j];
    for (int t = 0; t < 4; t++) {
      char c = letters[t];
      if ((!z.w.empty() && z.w.back() == ic(c)) ||
          (z.w.empty() && stem && !(t % 2)))
        continue;
      string f(n, 0);
      int rank = 0;
      for (int i = 0; i < n; i++)
        if (z.m[i]) {
          int y = h.tr[(unsigned char)z.m[i] - 1][t];
          if (y >= 0) {
            f[i] = 1 + y;
            rank++;
          }
        }
      if (rank < 2)
        continue;
      int ch = stem ? 0 : (mod + z.c + (t == 1) - (t == 3)) % mod,
          k = min(minext, z.k + t % 2);
      int cap = (stem || !exact_counts) ? 0 : abs(A) + 2;
      int plus = min(cap, z.plus + (t == 1)),
          minus = min(cap, z.minus + (t == 3));
      int phase = axial_mod > 1 ? (z.phase ^ int(t % 2 == 0)) : 0;
      int flux =
          (z.flux + (z.phase ? -1 : 1) * ((t == 1) - (t == 3)) + axial_mod) %
          axial_mod;
      char first = z.w.empty() ? c : z.w.front();
      string key = f + first + c + char(ch) + char(k) +
                   char(z.w.find_first_of("aA") != string::npos || !(t % 2)) +
                   char(plus) + char(minus) + char(phase) + char(flux);
      if (!seen.insert(key).second)
        continue;
      Word v{f, z.w + c, ch, k, plus, minus, phase, flux};
      todo.push_back(v);
      if (stem || (first != ic(c) && (ch == (3 * mod + 1 - A) % mod ||
                                      ch == (3 * mod - 1 - A) % mod)))
        out.push_back(v);
    }
  }
  return out;
}
void prepare_maps(Over const &h, vector<Word> &records) {
  const int n = h.tr.size();
  if (n > 64)
    return;
  auto line = [&](int p) {
    uint64_t mask = 0;
    for (int t : {0, 2}) {
      int i = p;
      do {
        mask |= uint64_t(1) << i;
        i = h.tr[i][t];
      } while (i >= 0 && i != p);
    }
    return mask;
  };
  uint64_t p = line(h.p), q = line(h.q);
  for (auto &w : records) {
    w.reverse.assign(n, 0);
    for (int i = 0; i < n; i++)
      if (w.m[i]) {
        int j = (unsigned char)w.m[i] - 1;
        w.reverse[j] = 1 + i;
        uint64_t x = uint64_t(1) << i, y = uint64_t(1) << j;
        w.incident |= x | y;
        if (x & p)
          w.start |= y;
        if (x & q)
          w.end |= y;
      }
  }
}
bool joins(Over const &h, Word const &s, Word const &d, int A, int C) {
  int n = h.tr.size();
  assert(n <= 250);
  // On each layer every vertex has at most three possible neighbors.
  int seen[500], queue[500], length = 1;
  fill(seen, seen + 2 * n, -1);
  Weight vals[500];
  queue[0] = h.p;
  seen[h.p] = 0;
  vector<Weight> loops;
  string sr = s.reverse, dr = d.reverse;
  if (sr.empty() || dr.empty()) {
    sr.assign(n, 0);
    dr.assign(n, 0);
    for (int i = 0; i < n; i++) {
      if (s.m[i])
        sr[(unsigned char)s.m[i] - 1] = i + 1;
      if (d.m[i])
        dr[(unsigned char)d.m[i] - 1] = i + 1;
    }
  }
  for (int k = 0; k < length; k++) {
    int i = queue[k];
    auto edge = [&](int dest, int t) {
      if (dest < 0)
        return;
      int j = seen[dest];
      Weight tag{};
      if (abs(t) == 1)
        tag.a = t;
      else if (t)
        tag.b = t / 2;
      auto z = compose(vals[k], tag);
      if (j < 0) {
        seen[dest] = length;
        queue[length] = dest;
        vals[length++] = z;
      } else if (j < k || (j == k && t >= 0)) {
        auto x = compose(z, neg(vals[j]));
        if (x.a || x.b || x.c)
          loops.push_back(x);
      }
    };
    if (i < n) {
      edge(h.tr[i][0], 1);
      edge(h.tr[i][2], -1);
      if (s.m[i])
        edge(n + (unsigned char)s.m[i] - 1, 0);
    } else {
      i -= n;
      if (sr[i])
        edge((unsigned char)sr[i] - 1, 0);
      if (d.m[i])
        edge(n + (unsigned char)d.m[i] - 1, 2);
      if (dr[i])
        edge(n + (unsigned char)dr[i] - 1, -2);
    }
  }
  if (seen[h.q] < 0)
    return false;
  auto target = compose({0, 0, -(A + C)}, neg(vals[seen[h.q]]));
  if (loops.size() <= 2)
    return span(loops, target);
  // Replay in the modular Heisenberg group for high-rank components.
  int m = 5;
  auto norm = [&](Weight w) {
    return int(((w.a % m + m) % m * m + (w.b % m + m) % m) * m +
               (w.c % m + m) % m);
  };
  vector<Weight> list{{}};
  set<int> known{0};
  for (size_t j = 0; j < list.size(); j++)
    for (auto z : loops) {
      auto v = compose(list[j], z);
      v = {v.a % m, v.b % m, v.c % m};
      if (known.insert(norm(v)).second)
        list.push_back(v);
    }
  return known.count(norm(target));
}
#include "round23_ac_proof_exact_charge.hpp"
bool integral_charge = false;
int test(Over const &h, int A, int C, int mod, int minext, string &witness) {
  if (h.tr.size() == 1) {
    witness = "full";
    return 1;
  }
  auto ss = gen(h, mod, true, A, minext),
       dd = integral_charge ? exact_language(h, C, minext)
                            : gen(h, mod, false, A, minext);
  prepare_maps(h, ss);
  prepare_maps(h, dd);
  for (auto &s : ss)
    for (auto &v : dd) {
      if (h.tr.size() <= 64 &&
          (!(s.start & v.incident) || !(s.end & v.incident)))
        continue;
      if (axial_mod > 1) {
        int flux = ((v.phase ? 2 : 0) * s.flux + (s.phase ? -1 : 1) * v.flux +
                    2 * axial_mod) %
                   axial_mod;
        if (flux != 1 && flux != axial_mod - 1)
          continue;
      }
      if (!integral_charge && v.c != (3 * mod + C) % mod)
        continue;
      if (exact_counts && !integral_charge) {
        int cap = abs(A) + 2, delta = v.plus - v.minus;
        if ((v.plus < cap && C > delta) || (v.minus < cap && C < delta))
          continue;
      }
      if (v.w.find_first_of("aA") == string::npos) {
        if (abs(C) >= 3 || C == 0)
          continue;
        string want(abs(C), C < 0 ? 'B' : 'b');
        if (v.w != want)
          continue;
      }
      if (!s.w.empty() &&
          (s.w.back() == ic(v.w[0]) || s.w.back() == v.w.back()))
        continue;
      if (s.w.empty() && ((v.w[0] | 32) != 'b' || (v.w.back() | 32) != 'b'))
        continue;
      if (2 * s.k + v.k < minext)
        continue;
      if (joins(h, s, v, A, C)) {
        witness = s.w + ":" + v.w;
        return 1;
      }
    }
  return 0;
}
#ifndef R23_SKELETON_NO_MAIN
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
      Over h(pat, gaps, d, o);
      vector<int> order{h.p}, loc(h.tr.size(), -1);
      loc[h.p] = 0;
      for (size_t j = 0; j < order.size(); j++) {
        for (int t = 0; t < 4; t++) {
          int v = h.tr[order[j]][t];
          if (v >= 0 && loc[v] < 0) {
            loc[v] = order.size();
            order.push_back(v);
          }
          cout << (v < 0 ? 0 : loc[v] + 1) << ",";
        }
      }
      assert(order.size() == h.tr.size());
      cout << "/" << loc[h.q] << "\n";
    }
    return 0;
  }

  if (argc == 2 && string(argv[1]) == "--control") {
    // The graph contains aabA (extreme signs +,+,-; internal gaps 0,1).
    Over h("++-", {0, 1}, 4, 0, "aabAbaabABaBABAAAbaBaaBabABAbAB");
    string w;
    assert(test(h, 1, 0, 7, 2, w));
    cout << "control passed\n";
    return 0;
  }
  if (argc < 6)
    return 2;
  string signs = argv[1];
  int d = stoi(argv[2]), code = stoi(argv[3]), o = stoi(argv[4]),
      minext = stoi(argv[5]);
  int A = count(signs.begin(), signs.end(), '+') -
          count(signs.begin(), signs.end(), '-');
  int mod = argc > 6 ? stoi(argv[6]) : 7;
  exact_counts = argc > 7;
  if (argc > 7 && string(argv[7]).rfind("axis", 0) == 0) {
    assert(A % 2 == 0);
    axial_mod = stoi(string(argv[7]).substr(4));
  }
  integral_charge = argc > 7 && string(argv[7]) == "integral";
  vector<int> gaps(signs.size() - 1);
  int x = code;
  for (int &i : gaps) {
    i = x % d;
    x /= d;
  }
  assert(!x);
  string custom = argc > 8 && string(argv[8]).rfind("custom=", 0) == 0
                      ? string(argv[8]).substr(7)
                      : "";
  Over h(signs, gaps, d, o, custom);
  if (argc > 8 && custom.empty()) {
    assert(h.tr.size() > 1);
    parity_cover(h, stoi(argv[8]), o);
  }
  cout << "{\"signs\":\"" << signs << "\",\"period\":" << d
       << ",\"residue\":" << code << ",\"orientation\":" << o
       << ",\"vertices\":" << h.tr.size() << ",\"passing\":[";
  bool first = true;
  for (int C : {1 - A, -1 - A}) {
    string w;
    if (test(h, A, C, mod, minext, w)) {
      if (!first)
        cout << ",";
      first = false;
      cout << "[" << C << ",\"" << w << "\"]";
    }
  }
  cout << "]}\n";
}
#endif
