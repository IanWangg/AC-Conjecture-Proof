// Emit finite automata for candidate opposite generators. Each arc records
// its ordinary b increment and its b increment signed by the a prefix.
#define R23_SKELETON_NO_MAIN
#include "round23_ac_proof_skeleton.cpp"
struct ArcW {
  int j, b, alt, t;
};
struct Lang {
  vector<Word> state;
  vector<vector<ArcW>> arcs;
  vector<uint64_t> weights;
  Lang(Over const &h, bool stem, int clip) {
    int n = h.tr.size();
    string id(n, 0);
    for (int i = 0; i < n; i++)
      id[i] = 1 + i;
    state.push_back({id, "", 0, 0});
    arcs.emplace_back();
    unordered_map<string, int> index;
    for (size_t i = 0; i < state.size(); i++) {
      auto v = state[i];
      for (int t = 0; t < 4; t++) {
        char c = letters[t];
        if ((!v.w.empty() && v.w.back() == ic(c)) ||
            (v.w.empty() && stem && !(t % 2)))
          continue;
        string f(n, 0);
        int rank = 0;
        for (int l = 0; l < n; l++)
          if (v.m[l]) {
            int x = h.tr[(unsigned char)v.m[l] - 1][t];
            if (x >= 0) {
              f[l] = 1 + x;
              rank++;
            }
          }
        if (rank < 2)
          continue;
        int k = min(clip, v.k + t % 2), bit = v.phase ^ (1 - t % 2),
            b = (t == 1) - (t == 3);
        bool pure = v.w.find_first_of("aA") == string::npos && t % 2;
        string key = f + (v.w.empty() ? c : v.w[0]) + c + char(k) + char(bit) +
                     char(pure);
        auto [it, fresh] = index.emplace(key, state.size());
        int j = it->second;
        if (fresh) {
          Word vnew{f, v.w + c, 0, k};
          vnew.phase = bit;
          state.push_back(vnew);
          arcs.emplace_back();
        }
        arcs[i].push_back({j, b, v.phase ? -b : b, t});
      }
    }
    weights.resize(state.size());
    vector<pair<int, int>> queue{{0, 0}};
    weights[0] = 1;
    for (size_t i = 0; i < queue.size(); i++) {
      auto [j, v] = queue[i];
      for (auto e : arcs[j]) {
        int w = ((v / 6 + e.b + 6) % 6) * 6 + (v % 6 + e.alt + 6) % 6;
        uint64_t m = uint64_t(1) << w;
        if (!(weights[e.j] & m)) {
          weights[e.j] |= m;
          queue.emplace_back(e.j, w);
        }
      }
    }
  }
  void emit() const {
    cout << "[";
    for (size_t i = 0; i < arcs.size(); i++) {
      if (i)
        cout << ",";
      cout << "[";
      for (size_t j = 0; j < arcs[i].size(); j++) {
        if (j)
          cout << ",";
        auto e = arcs[i][j];
        cout << "[" << e.j << "," << e.b << "," << e.alt << "," << e.t << "]";
      }
      cout << "]";
    }
    cout << "]";
  }
};
int main(int argc, char **argv) {
  if (argc < 6)
    return 2;
  string pat = argv[1];
  int m = stoi(argv[2]), code = stoi(argv[3]), o = stoi(argv[4]),
      clip = stoi(argv[5]);
  int A =
      count(pat.begin(), pat.end(), '+') - count(pat.begin(), pat.end(), '-');
  assert(A % 2 == 0);
  vector<int> gaps(pat.size() - 1);
  for (int &i : gaps) {
    i = code % m;
    code /= m;
  }
  Over h(pat, gaps, m, o, argc > 6 ? argv[6] : "");
  assert(h.tr.size() > 1);
  Lang S(h, true, clip), D(h, false, clip);
  cout << "{\"stem\":";
  S.emit();
  cout << ",\"core\":";
  D.emit();
  cout << ",\"pairs\":[";
  bool first = true;
  for (int C : {1 - A, -1 - A})
    for (int i = 0; i < (int)S.state.size(); i++)
      for (int j = 1; j < (int)D.state.size(); j++) {
        auto &s = S.state[i];
        auto &d = D.state[j];
        if (d.w.front() == ic(d.w.back()) || 2 * s.k + d.k < clip)
          continue;
        if (s.w.empty()) {
          if ((d.w.front() | 32) != 'b' || (d.w.back() | 32) != 'b')
            continue;
        } else if (s.w.back() == ic(d.w.front()) || s.w.back() == d.w.back())
          continue;
        if (d.w.find_first_of("aA") == string::npos) {
          if (C == 0 || abs(C) > 2)
            continue;
          string u(abs(C), C < 0 ? 'B' : 'b');
          if (d.w != u)
            continue;
        }
        uint64_t mask = (D.weights[j] >> (6 * ((C % 6 + 6) % 6))) & 63;
        if (!mask)
          continue;
        int ls = d.phase ? 2 : 0, ld = s.phase ? -1 : 1;
        bool pass = false;
        for (int b = 0; b < 6 && !pass; b++)
          for (int a = 0; a < 6; a++)
            if ((mask >> b & 1) && (S.weights[i] & (uint64_t(0x41041041) << a |
                                                    uint64_t(1) << (30 + a)))) {
              int f = (ls * a + ld * b + 6) % 6;
              if (f == 1 || f == 5)
                pass = true;
            }
        if (!pass || !joins(h, s, d, A, C))
          continue;
        if (!first)
          cout << ",";
        first = false;
        cout << "[" << i << "," << j << "," << C << "," << ls << "," << ld
             << ",\"" << s.w << "\",\"" << d.w << "\"]";
      }
  cout << "]}\n";
}
