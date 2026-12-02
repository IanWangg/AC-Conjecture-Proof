// End states of the inverse-map language with a prescribed integral charge.
// Saturate paths whose charge word freely reduces to the identity in Z.
#pragma once
struct ChargeEdge {
  int dest, weight;
};
vector<Word> exact_language(Over const &h, int goal, int clip) {
  const int n = h.tr.size();
  string id(n, 0);
  for (int i = 0; i < n; i++)
    id[i] = 1 + i;
  vector<Word> states{{id, "", 0, 0}};
  vector<vector<ChargeEdge>> arcs(1);
  unordered_map<string, int> index;
  for (size_t i = 0; i < states.size(); i++) {
    auto z = states[i];
    for (int t = 0; t < 4; t++) {
      char c = letters[t];
      if (!z.w.empty() && z.w.back() == ic(c))
        continue;
      string f(n, 0);
      int rank = 0;
      for (int j = 0; j < n; j++)
        if (z.m[j]) {
          int k = h.tr[(unsigned char)z.m[j] - 1][t];
          if (k >= 0) {
            f[j] = 1 + k;
            rank++;
          }
        }
      if (rank < 2)
        continue;
      int count = min(clip, z.k + t % 2), weight = (t == 1) - (t == 3);
      bool pure = z.w.find_first_of("aA") == string::npos && t % 2;
      char first = z.w.empty() ? c : z.w[0];
      string key = f + first + c + char(count) + char(pure);
      auto [r, fresh] = index.emplace(key, int(states.size()));
      int j = r->second;
      if (fresh) {
        states.push_back({f, z.w + c, 0, count});
        arcs.emplace_back();
      }
      arcs[i].push_back({j, weight});
    }
  }
  int src = 0;
  for (int k = 0; k < abs(goal); k++) {
    int j = arcs.size();
    arcs.push_back({{src, goal < 0 ? 1 : -1}});
    src = j;
  }
  int N = arcs.size();
  vector<vector<ChargeEdge>> backward(N);
  vector<vector<int>> out(N), in(N);
  vector<uint8_t> present(size_t(N) * N);
  vector<pair<int, int>> pending;
  auto add = [&](int i, int j) {
    auto &bit = present[size_t(i) * N + j];
    if (bit)
      return;
    bit = 1;
    out[i].push_back(j);
    in[j].push_back(i);
    pending.emplace_back(i, j);
  };
  for (int i = 0; i < N; i++) {
    add(i, i);
    for (auto e : arcs[i]) {
      backward[e.dest].push_back({i, e.weight});
      if (!e.weight)
        add(i, e.dest);
    }
  }
  for (size_t z = 0; z < pending.size(); z++) {
    auto [i, j] = pending[z];
    // Appending to out[i] or in[j] cannot invalidate the traversed
    // lists except on a diagonal item, where transitivity is vacuous.
    if (i != j) {
      for (int k : in[i])
        add(k, j);
      for (int l : out[j])
        add(i, l);
    }
    for (auto l : backward[i])
      if (l.weight)
        for (auto r : arcs[j])
          if (l.weight == -r.weight)
            add(l.dest, r.dest);
  }
  vector<Word> result;
  for (int i = 1; i < (int)states.size(); i++)
    if (present[size_t(src) * N + i]) {
      auto v = states[i];
      if (v.w[0] == ic(v.w.back()))
        continue;
      // A pure core of given charge has a unique spelling. The actual
      // spelling has the recorded map; reconstruct it for later checks.
      if (v.w.find_first_of("aA") == string::npos) {
        if (!goal || abs(goal) > 2)
          continue;
        v.w = string(abs(goal), goal < 0 ? 'B' : 'b');
      }
      v.c = goal;
      result.push_back(v);
    }
  return result;
}
