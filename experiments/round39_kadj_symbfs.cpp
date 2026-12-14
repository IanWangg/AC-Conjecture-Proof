// Round 39, track kadj: undirected frozen-family search (Round 38 coverage Lemma 1: forward moves, B-moves, (D') moves) from a start
// word s in G_W = <x, y | W>, with target words.  Reuses frozen_family_sym of experiments/round38_coverage_open.cpp unchanged (its
// main() is renamed).  Usage:  symbfs W s CAP BUDGET t1,t2,...   Prints the ball size by length, whether the ball is complete
// (no budget hit), and which targets (cyclic words up to inversion) lie in the undirected component of s inside the cap.
// Build: g++ -O2 -march=native -std=c++17 -o symbfs39 experiments/round39_kadj_symbfs.cpp   (from the repository root)
#define main open38_main
#include "round38_coverage_open.cpp"
#undef main
int main(int argc, char** argv) {
  if (argc < 6) { fprintf(stderr, "usage: %s W s CAP BUDGET t1,t2,...\n", argv[0]); return 1; }
  W w = s2w(argv[1]), s = s2w(argv[2]); cyc_reduce(w); cyc_reduce(s);
  int C = atoi(argv[3]); size_t B = strtoull(argv[4], nullptr, 10);
  vector<W> tg; { stringstream ss(argv[5]); string item; while (getline(ss, item, ',')) { W t = s2w(item); cyc_reduce(t); tg.push_back(canon_cyc(t)); } }
  auto t0 = chrono::steady_clock::now();
  vector<W> ball = frozen_family_sym(w, s, C, B);
  double dt = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  map<int, size_t> bylen; for (auto& q : ball) bylen[(int)q.size()]++;
  printf("SYMBFS W %s s %s cap %d: ball %zu words%s (B-move firsts %zu, C-move firsts %zu), %.1fs\n  by length:", w2s(w).c_str(), w2s(s).c_str(), C,
         ball.size(), ball.size() >= B ? " BUDGET HIT (incomplete)" : " (complete component inside the cap)", NSYM_B, NSYM_C, dt);
  for (auto& kv : bylen) printf(" %d:%zu", kv.first, kv.second); printf("\n");
  set<W> S(ball.begin(), ball.end());
  for (auto& t : tg) printf("  target %s: %s\n", w2s(t).c_str(), S.count(t) ? "IN THE COMPONENT (conjugate to s^{+-1} in G_W)" : "not in the component inside the cap");
  return 0;
}
