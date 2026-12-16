// Round 52 en §2.4: the reflection a candidate torus partner would carry.  For input lines "W t F1;F2;..." (W a frozen class word,
// t a candidate torus partner, F_i the frame D-coset representatives of W's components from the signature C lines, a,b,c,d),
// computes with the closure engine's own functions (experiments/round40_en_open.cpp, included unchanged: torus_info, refl_U,
// in_ref, REF = <D, -1> from the run script's --ref list) the hidden reflection R = F loc(t) F^-1 that the state (W, t) would
// have if it were in Fam(W, [s]), and whether R lies in D.  Output: "W t P inD k outD m R ..." per line.
// Build: g++ -O2 -std=c++17 -o candrefl experiments/round52_en_candrefl.cpp   (run from the experiments directory or adjust the
// include path); usage: candrefl < input
#define main engine_main
#include "round40_en_open.cpp"
#undef main
int main() {
  init_sps();   // signed-permutation tables used by wcanon (as in the engine's main)
  string refs = "-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1";
  { vector<M2> g; stringstream ss(refs); string item;
    while (getline(ss, item, ';')) { int v[4]; sscanf(item.c_str(), "%d,%d,%d,%d", &v[0], &v[1], &v[2], &v[3]); g.push_back({v[0], v[1], v[2], v[3]}); }
    g.push_back({-1, 0, 0, -1}); REF = closure(g, 100); }
  fprintf(stderr, "# |<D, -1>| = %zu\n", REF.size());
  string Wd, t, Fs;
  while (cin >> Wd >> t >> Fs) {
    TorusInfo T = torus_info(s2w(t));
    if (!T.torus || T.Q != 2) { printf("%s %s NOT-T(2,P)\n", Wd.c_str(), t.c_str()); continue; }
    int nin = 0, nout = 0; string Rs;
    stringstream ss(Fs); string item;
    while (getline(ss, item, ';')) {
      long long v[4]; sscanf(item.c_str(), "%lld,%lld,%lld,%lld", &v[0], &v[1], &v[2], &v[3]);
      M2 F = {v[0], v[1], v[2], v[3]}; M2 R = refl_U(T, F);
      if (in_ref(R)) nin++; else nout++;
      Rs += (Rs.empty() ? "" : ";") + mstr(pnorm(R));
    }
    printf("%s %s P %d inD %d outD %d R %s\n", Wd.c_str(), t.c_str(), T.P, nin, nout, Rs.c_str());
  }
  return 0;
}
