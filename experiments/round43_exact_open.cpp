// round43_exact_open.cpp -- Round 43, track exact.  Copy of experiments/round40_exact_open.cpp (Round 40, track exact; the phase-1
// closure engine used for V20b bwl 27 in Rounds 41 and 42) with three additions (research/round-43-exact.md); without the new options the
// program behaves exactly as round40_exact_open.cpp:
//  * --ckptfile FILE with --ckptnode N or --ckpttime S: the closure BFS writes its complete state to FILE before processing node N
//    (resp. before the first node index divisible by 500 reached after S seconds) and exits (status 0).  The state is everything the
//    remaining BFS and the post-BFS output read: the node list (all fields), the classes (word, WL, Stab generators, torus flag), the
//    recorded-state table VIS and the raw-word table VISRAW (open-addressing tables dumped slot by slot, so that the restored tables are
//    identical), the interned D-coset names, components, node->component map, end states, exact torus family keys, hub caches and
//    deduplication set, every counter (local and global) and the elapsed time.  Caches that only affect speed (reverse-move tables,
//    torus blocks) are not saved.  --ckptend writes the state after the BFS queue is exhausted (before the post-BFS output).
//  * --resume FILE: no seed processing; the state is read from FILE (the options must be those of the run that wrote it: checked) and
//    the BFS continues at the saved node index.  The progress lines "# node i / q" of a segmented run are those of a one-pass run.
//  * --capcls FILE (lines "W CAP"): after the BFS queue is exhausted, every component of the listed classes is re-explored at cap CAP
//    (undirected ball of the component's start word): each word of length <= L not yet in the component is added to it and processed as
//    a state of the component's node (same frame), and the BFS continues with whatever these states spawn.  The re-exploration is node
//    kind 4 ("extracap") in the signature; its N line points to the re-explored component.  Used to make the two P3 components of
//    V20b bwl 27 L 27 whose Dehn-reduced partner is joined only at cap 28 exact (research/round-42-exact.md section 1.6).
//    Torus classes (exact families) are skipped with a message; hub classes get a warning (their hub tests are not repeated).
//  * memory: the "# signature:" count line is computed without string sets and Stab(W) is not cached for classes with trivial
//    stabiliser (the Round 40 code ran out of the 3 GB limit there after the V20b bwl 27 BFS, after writing --sig and --dumpclasses).
//  * --capclsinline FILE (same format; validation of --capcls only, not with checkpoints): the listed classes use cap max(L, CAP) for
//    every frozen-family ball during the BFS itself.  On V22 bwl 24 L 28 with 3,000 classes at cap 32 both modes give the same classes,
//    states, end states and component multiset (research/round-43-exact.md section 1.2).
// ---------------------------------------------------------------- Round 40 header follows
// round40_exact_open.cpp -- Round 40, track exact.  Copy of experiments/round39_undirected_open.cpp (Round 39, track undirected) with
// the following additions (research/round-40-exact.md); without the new options the closure behaves as round39_undirected_open.cpp
// (checked: E562 bwl 30 L 32 signature byte-identical to Round 39):
//  * PieceInfo piece_info(W): longest piece m and longest products P2, P3, P4 of 2, 3, 4 pieces (greedy), P3 / C'(1/6) / proper power
//    flags, E(W) of Theorems 1'/2 and Estar(W) of Theorem 3 (Round 40).  --pieceinfo FILE prints them (cross-checked against the
//    independent experiments/round40_exact_p3caps.py, 0 mismatches on 252,472 classes).
//  * ball_packed(W, s, cap, ...): the undirected ball (forward moves, B-moves, (D') moves; the same word set as frozen_family_sym)
//    with 128-bit packed keys (2 bits per letter, length in the top byte, words <= 60 letters), an open-addressing key set, a queue of
//    keys (no per-word allocation), a fast canonical form (least rotation of the word and of its inverse on doubled arrays), and a
//    windowed forward-move enumeration: a forward move z -> cyc(rot_i(z) rot_j(W^e)) can only have length <= cap if z and
//    (W^e)^-1 share a cyclic segment of length >= ceil((|z| + |W| - cap) / 2); only such alignments are examined (index of the
//    segments of (W^e)^-1 of the needed length; full loop when the needed length is <= 0 or >= 32, or with --nowindow).
//    --ballcheck FILE (lines "W s C") compares ball_packed with frozen_family_sym word for word.
//  * --p3scan FILE (lines "W s L0 CAP BUDGET [tag]"): partners of length <= L0 in the packed balls of caps L0 and CAP;
//    SAME = equal partner sets and both balls complete (env P3SCAN_TLIMIT = time limit in seconds).
//  * --thm3check FILE (lines "W s EXTRA [budget]"): falsification test of Theorem 3 (every t in the ball of cap |s| + Estar + EXTRA
//    must lie in the ball of cap max(|s|,|t|) + Estar) and the largest observed excess c_min(t) - max(|s|,|t|); with env THM3_ANY
//    also non-P3 classes (Estar := 0: a "violation" is then only an observed excess > 0, a heuristic datum for Question 4).
//  * --p3exact [--p3budget N]: in the closure, P3 classes (not proper powers) with max(L, |s|) + Estar <= 60 use the packed ball of
//    that cap (exact family by Theorem 3).  Implemented but NOT exercised in a closure in Round 40 (untested there).
//  * --descend: the greedy phase for start words longer than 60 builds only the minimal-length moves (same result as Round 39);
//    counters for start words longer than 120 letters (the old --mcap default) and how far they descend.
// ---------------------------------------------------------------- Round 39 header follows
// round39_undirected_open.cpp -- Round 39, track undirected.  Copy of experiments/round38_coverage_open.cpp (Round 38, track coverage)
// with three additions; without the new flags the program behaves exactly as round38_coverage_open.cpp:
//  * --symconnect: the cross-component family test and the hub membership search use frozen_connect_sym, a bidirectional search in
//    the UNDIRECTED frozen graph (neighbours = forward moves, B-moves and (D') moves, research/round-38-coverage.md Lemma 1) instead of
//    the directed bidirectional frozen_connect.  Every edge is an AC move, so a connection is still an exact proof of conjugacy (Lemma D);
//    FAMESC lines are followed by a FAMESCPATH line with the explicit path.  Not finding a connection proves nothing (as before).
//  * --descend: a non-torus node whose start word s is longer than L is first descended: greedy length-decreasing forward moves, then
//    (if still longer than L) a search of the undirected ball of cap |current word| for a strictly shorter word (budget --descbudget),
//    repeated.  Every step is an AC move inside Fam(W,[s]), so the descended word s' is a partner of s.  The frozen search then starts
//    from s' (the start word s is still processed as a state); with --c16exact the cap is max(L, |s'|) + 4m - 1 (Theorem 1 of Round 38
//    applies to the descended word).  A node whose descended word lies in an explored component is skipped after the frame comparison
//    (the same rule as for start words in explored components).
//  * --c16exact uses E(W) = max(2m, 10m - |W|, 16m - 2|W|) (Theorem 1') instead of 4m - 1 when --e1prime is given.
// ---------------------------------------------------------------- Round 38 header follows
// round38_coverage_open.cpp -- Round 38, track coverage.  Copy of experiments/round37_exact_open.cpp (Round 37, track exact) with:
//  * frozen_family_fast: the frozen-family BFS with the same moves s -> cyc(rot_i(s) rot_j(W^{+-1})) enumerated in the same order, the
//    same deduplication (canonical cyclic word up to inversion) and the same budget rule as frozen_family, so its output (words AND
//    order) is identical; a move is only built when its cyclically reduced length can be <= the cap (the two junction cancellations
//    k1, k2 are computed first; degenerate cases fall back to the general cyc_reduce).  Validated against frozen_family by --bfscheck
//    and by reproducing Round 37 closures line for line (research/round-38-coverage.md).  --slowbfs restores the old function.
//  * --bfscap C (C >= L): non-torus frozen families are searched by BFS inside the ball of cap C, but only the words of length <= L
//    (and the start word) are processed as states (end-state test, recording, switching, hub tests).  So the closure contains every
//    state of the --L L closure plus every partner of length <= L that is joined to a node's start word by a frozen path whose words
//    have length <= C.  This is the coverage repair of Round 37 section 2.3, applied to every component and iterated by the closure.
//    The torus slices (--exacttorus) are unchanged (they are exact already).  Default C = L (identical to Round 37).
//  * --bfscheck FILE: lines "W s cap [budget]": frozen_family and frozen_family_fast must return the same list (validation).
//  * --famballs2 FILE: lines "W s L0 CAP [budget]": like --famballs but with the fast BFS (cap studies for the partner bound).
// ---------------------------------------------------------------- Round 37 header follows
// round37_exact_open.cpp -- Round 37, track exact.  Copy of experiments/round36_torus_open.cpp (Round 36, track torus) with one
// change: classes whose Stab(W) closure in GL2(Z) exceeds 96 elements ("Stab infinite/large", skipped by the Round 35/36 family
// test) are no longer silently skipped.  With --infstab FILE every such class is written to FILE as an INFSTAB block (class word,
// the Stab(W) generators found by the McCool level-graph search with their sequences and matrices, every component with start
// partner, frame and node, and the reference group D).  The decision procedure for these blocks (McCool stabiliser, HNN /
// Magnus-Moldavanskii splitting, free-by-cyclic structure, Alexander-polynomial homology obstruction, at most one twist per
// component pair, finite-quotient fallback) is experiments/round37_exact_infstab.py, run on FILE as the next pipeline step.
// Further Round 37 additions (none changes a closure's searches or its Round 36 output lines):
//  * a counter of the states dropped because of --maxnodes, printed as "# Round 37: states not expanded because the node cap
//    --maxnodes N was reached: K" (with "(NOT A CLOSURE)" if K > 0); before, such spawns were dropped without any message;
//  * diagnostics --famball W,s,L0,Lmax[,budget], --famballs FILE, --famnew W,s,L0,CAP,BWL,CLASSFILE (partners of length <= L0 in
//    frozen BFS balls of growing caps) and --budget2 N (BFS budget for nodes of depth >= 2; with --depth 2 and N = 1 the children of
//    given start states are recorded in the signature without being explored).
//
// ---------------------------------------------------------------- Round 36 header (round36_torus_open.cpp) follows
// round34_openend_open.cpp -- Round 34, track openend.  Extension of experiments/round33_bridge4_open.cpp (Round 33,
// track bridge4; all word code, Whitehead canonical form, torus test, frozen-family searches, frames and the reflection
// test R_U(t) are kept verbatim, so conventions are identical).  New in Round 34:
//
// (1) HUB-FAMILY TELEPORT (--hub).  For every frozen class W met, all readings W ~ H(A,B,e) = x^A y x^B y^-e
//     (|e| >= 2) on the Whitehead-minimal level are listed (level BFS, shape test on every rotation of every level
//     word and its inverse; the automorphism psi with psi(H(A,B,e)) ~ W^{+-1} is re-checked by substitution).  For
//     every unimodular Lemma-S partner t = psi(x^a y^-1 x^-B y^-1) (type T(2,a+B); (e-1)(a-B) - 2(A+B) = +-1) and
//     t' = psi(x^(a+A) y^-(e+1)) when that is of type T(2,.) (|a+A| = 2, Round 33 Corollary S'), in W's coordinates,
//     the reflection the partner WOULD carry in the node's family is computed, R = F mu(phi_t)^-1 B0 mu(phi_t) F^-1
//     (F = the node frame, shared by all states of Fam(W,[s]); Lean hidden_mem_stab).  If R is outside D, membership
//     t in Fam(W,[s]) is decided positively by (a) the node's own BFS ball or (b) a bidirectional frozen BFS between s
//     and t (partner cap max(|s|,|t|) + --hslack, budget --hbudget).  A positive answer is an explicit AC chain to a
//     state (W, t) with frame F, i.e. R in S^(U) \ D: HUBESC (exact).  Otherwise the triple (W, s, t) is printed as
//     HUBOPEN (undecided; to be separated by finite quotients).  When membership is established the state (W, t) is a
//     genuine state of the class with frame F, and with --reenter its torus family is entered (item 2).
// (2) RE-ENTRY INTO TORUS FAMILIES (--reenter).  Every T(2,P) relator t met in a state (W, t) with frame F (end states
//     of frozen BFS, hub partners shown to be members) becomes a new node with t frozen: (x^P y^2, nu(W)) with frame
//     F mu(nu)^-1, nu(t) = x^P y^2.  Its frozen family is searched like any other (moves with t frozen, words <= L), so
//     new T(2,.) families met on the way (E72's t19 family is of this kind) are continued instead of ended.
// (3) EXACT SKIP OF REPEATED COMPONENTS.  A node whose start word (as a cyclic word, before Stab-canonicalisation) was
//     already visited by an earlier BFS of the same class lies in an explored component of the length-L graph; its frame
//     is compared with the recorded one (a difference is a frame coincidence) and its BFS is skipped.
// (4) --node "W,s,a,b,c,d" adds explicit start states (W need not be canonical); --connect W a b L budget runs one
//     bidirectional frozen BFS (prints the path).
// All additions are exact in the same sense as Round 33: every hit is an explicit chain of frozen paths; every miss is
// a statement bounded by (wl, bwl, L, budget, depth, hslack, hbudget) and by the seed caps.
//
// ---------------------------------------------------------------- original Round 33 header follows
// round33_bridge4_open.cpp (original name) -- Round 33, track bridge4.  New driver; the word utilities, Whitehead maps, signed
// permutations, the single-word canonical form (wcanon), the torus test and the frozen-family searches are copied
// verbatim from experiments/round32_bridge3_fl2.cpp (Round 32, track bridge3), so conventions are identical.
//
// OPEN-END FROZEN CLOSURE (exact; no quotient filters, no candidates).
//
// Why.  The family-length-2/3 test of round32_bridge3_fl2.cpp only joins two TELEPORT STATES OF THE SEED FAMILIES.
// E72's certified escape (Round 30) is a half-bridge  T(2,3) -> o11 -> o9 -> o14 -> (t19, o14)  whose end state lies
// in a T(2,3) family with a different key from every seed family (Round 32 mech2 Section 1.3), followed by the hidden
// reflection of t19.  Such a chain is invisible to the seed-to-seed test at every cap.  By Round 28 Theorem 1.1, for
// U18a, V20a, V20b, V20c, V22 (and F3) S^(U) is infinite iff some T(2,n) relator t in a state of the class has its
// hidden reflection, in U's frame, outside D.  This program tests exactly that along explicit frozen paths.
//
// Hidden reflection.  If phi(t) ~ (x^P y^2)^{+-1} (P odd) then beta: x -> x, y -> x^-P y^-1 maps x^P y^2 to a
// conjugate of its inverse and induces the identity on <x,y | x^P y^2> (there x^-P = y^2), so for every partner s the
// state (t, s) is AC-equivalent (frozen move, R26 Lemma 1.2) to its image under beta_t = phi^-1 beta phi.  If F is a
// frame of (t, s) (gamma(t, s) ~AC U, mu(gamma) = F), then F mu(beta_t) is another one, hence
//     R_U(t) = F mu(phi)^-1 B0 mu(phi) F^-1  lies in S^(U),   B0 = mu(beta) = [[1,-P],[0,-1]].
// For a teleport seed (frame Phi mu(phi)) this is Phi B0 Phi^-1, the family's own reflection (checked: must lie in D).
//
// Closure.  Nodes are states (W, s) with W the canonical representative of a non-torus Aut-class (frozen) and s a
// cyclic word, with a frame F.  Start: every teleport seed (r, s) with s non-torus of Whitehead length <= --wl,
// normalised to (W_s, beta(r)), frame F mu(beta)^-1.  Processing a node = breadth-first search of the frozen family
// Fam(W, [s]) (moves s -> cyc(rot(s) rot(W^{+-1})), |s'| <= --L, at most --budget states); every state (W, s') found
// has the same frame F (AC moves).  For every s':
//   * s' torus of type T(2,P): R_U(s') is computed; R_U outside D is an ESCAPE (exact, by the explicit chain);
//   * every state is recorded with its D-coset of frames, after canonicalising s' under Stab(W) (frame adjusted);
//     reaching a recorded state with a different D-coset is a FRAME COINCIDENCE, g = F' F^-1 in S^(U) outside D,
//     also an exact escape (this contains every seed-to-seed bridge whose frozen paths stay below --L, since the
//     seed states themselves are recorded first);
//   * s' non-torus with WL(s') <= --bwl and depth < --depth: new node (W_{s'}, delta(W)), frame F mu(delta)^-1,
//     delta(s') = W_{s'} canonical (family length + 1).
// What is exhausted by a run (wl, bwl, L, budget, depth): every chain of at most `depth` frozen non-torus families
// starting at a seed state with first frozen relator of WL <= wl, later frozen relators of WL <= bwl, each frozen run
// staying inside the length-L ball of the BFS (in the frame where its frozen relator is canonical), provided no
// search hit the budget (reported).  Nothing found proves nothing beyond these bounds.
//
// Modes:  open --ref "a,b,c,d;..." --wl N --bwl N --L N --budget N --depth K SEEDFILE...
//         open --pairs  < lines "k r0 r1"   (analysis of certificate states: classes, WL, lengths in the frozen frame)
//
// Build: g++ -O2 -march=native -std=c++17 -o open round33_bridge4_open.cpp
#include <bits/stdc++.h>
using namespace std;
typedef uint8_t u8; typedef int64_t i64; typedef uint64_t u64; typedef vector<u8> W;

static inline u8 INV(u8 l) { return l ^ 1; }
static const char LC[4] = {'x', 'X', 'y', 'Y'};
static string w2s(const W& w) { string r; for (u8 l : w) r += LC[l]; return r; }
static W s2w(const string& s) { W w; for (char c : s) { int l = c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : c == 'Y' ? 3 : -1; if (l < 0) { fprintf(stderr, "bad letter in %s\n", s.c_str()); exit(1); } w.push_back((u8)l); } return w; }
static void free_reduce(W& s) { size_t m = 0; for (size_t i = 0; i < s.size(); i++) { if (m > 0 && s[m - 1] == INV(s[i])) m--; else s[m++] = s[i]; } s.resize(m); }
static void cyc_reduce(W& s) {
  free_reduce(s);
  size_t lo = 0, hi = s.size();
  while (hi - lo >= 2 && s[lo] == INV(s[hi - 1])) { lo++; hi--; }
  W t(s.begin() + lo, s.begin() + hi); s.swap(t);
}
static size_t least_rot(const W& s) {
  size_t n = s.size(), i = 0, j = 1, k = 0;
  if (n <= 1) return 0;
  while (i < n && j < n && k < n) {
    u8 a = s[(i + k) % n], b = s[(j + k) % n];
    if (a == b) { k++; continue; }
    if (a > b) i = i + k + 1; else j = j + k + 1;
    if (i == j) j++;
    k = 0;
  }
  return min(i, j);
}
static W rotate_to(const W& s, size_t r) { W o(s.size()); for (size_t i = 0; i < s.size(); i++) o[i] = s[(r + i) % s.size()]; return o; }
static W inverse(const W& s) { W o(s.size()); for (size_t i = 0; i < s.size(); i++) o[i] = INV(s[s.size() - 1 - i]); return o; }
static W canon_cyc(const W& s) { W a = rotate_to(s, least_rot(s)); W iv = inverse(s); W b = rotate_to(iv, least_rot(iv)); return a <= b ? a : b; }

struct M2 { i64 a, b, c, d; };
static inline M2 mul(const M2& p, const M2& q) { return {p.a*q.a + p.b*q.c, p.a*q.b + p.b*q.d, p.c*q.a + p.d*q.c, p.c*q.b + p.d*q.d}; }
static inline i64 det(const M2& m) { return m.a * m.d - m.b * m.c; }
static inline M2 minv(const M2& m) { i64 e = det(m); return {e * m.d, -e * m.b, -e * m.c, e * m.a}; }
static inline bool meq(const M2& p, const M2& q) { return p.a == q.a && p.b == q.b && p.c == q.c && p.d == q.d; }
static const M2 I2 = {1, 0, 0, 1};
static M2 pnorm(const M2& m) { i64 f = m.a != 0 ? m.a : m.b != 0 ? m.b : m.c != 0 ? m.c : m.d; return f > 0 ? m : M2{-m.a, -m.b, -m.c, -m.d}; }
static string mstr(const M2& m) { char b[200]; snprintf(b, sizeof b, "%lld,%lld,%lld,%lld", (long long)m.a, (long long)m.b, (long long)m.c, (long long)m.d); return b; }

// Whitehead maps (rank 2): 0: x->xy  1: x->xY  2: y->yx  3: y->yX ; 4: swap x<->y, 5: x->X, 6: y->Y
static const u8 NONE = 255;
static const u8 WS[4][4][2] = {
  {{0, 2}, {3, 1}, {2, NONE}, {3, NONE}},
  {{0, 3}, {2, 1}, {2, NONE}, {3, NONE}},
  {{0, NONE}, {1, NONE}, {2, 0}, {1, 3}},
  {{0, NONE}, {1, NONE}, {2, 1}, {0, 3}},
};
static const M2 WM[4] = {{1, 0, 1, 1}, {1, 0, -1, 1}, {1, 1, 0, 1}, {1, -1, 0, 1}};
static W wh_subst(int k, const W& s) { W o; o.reserve(2 * s.size()); for (u8 l : s) { o.push_back(WS[k][l][0]); if (WS[k][l][1] != NONE) o.push_back(WS[k][l][1]); } return o; }
struct SP { u8 L[4]; M2 M; };
static SP SPS[8];
static void init_sps() {
  for (int p = 0; p < 8; p++) {
    int sw = p >> 2, ex = (p >> 1) & 1, ey = p & 1;
    u8 ix = sw ? 2 : 0, iy = sw ? 0 : 2;
    if (ex) ix ^= 1;
    if (ey) iy ^= 1;
    SPS[p].L[0] = ix; SPS[p].L[1] = ix ^ 1; SPS[p].L[2] = iy; SPS[p].L[3] = iy ^ 1;
    auto ev = [](u8 l, int& ex_, int& ey_) { int s = (l & 1) ? -1 : 1; if (l >> 1) { ex_ = 0; ey_ = s; } else { ex_ = s; ey_ = 0; } };
    int a, c, b, d; ev(ix, a, c); ev(iy, b, d);
    SPS[p].M = {a, b, c, d};
  }
}
static W sp_image(int p, const W& s) { W o(s.size()); for (size_t i = 0; i < s.size(); i++) o[i] = SPS[p].L[s[i]]; return o; }
static void wh_deltas(const W& s, int d[4]) {
  int n = (int)s.size(); int cnt[4] = {0, 0, 0, 0}; int bg[4][4]; memset(bg, 0, sizeof bg);
  for (int i = 0; i < n; i++) { cnt[s[i]]++; bg[s[i]][s[(i + 1) % n]]++; }
  int nx = cnt[0] + cnt[1], ny = cnt[2] + cnt[3];
  d[0] = nx - 2 * (bg[0][3] + bg[2][1]);
  d[1] = nx - 2 * (bg[0][2] + bg[3][1]);
  d[2] = ny - 2 * (bg[2][1] + bg[0][3]);
  d[3] = ny - 2 * (bg[2][0] + bg[1][3]);
}
static const int GSP[3] = {4, 2, 1};
static inline M2 gmat(int g) { return g < 4 ? WM[g] : SPS[GSP[g - 4]].M; }
static inline int ginv(int g) { return g < 4 ? (g ^ 1) : g; }
// generator as a homomorphism on (linear) words, free reduction only
static W gen_subst(int g, const W& s) { W o = g < 4 ? wh_subst(g, s) : sp_image(GSP[g - 4], s); free_reduce(o); return o; }
static W gen_cyc(int g, const W& s) { W o = g < 4 ? wh_subst(g, s) : sp_image(GSP[g - 4], s); cyc_reduce(o); return o; }
static W apply_seq(const vector<int>& seq, const W& s) { W o = s; for (int g : seq) o = gen_subst(g, o); cyc_reduce(o); return o; }
static M2 seq_mat(const vector<int>& seq) { M2 T = I2; for (int g : seq) T = mul(gmat(g), T); return T; }
static vector<int> seq_inv(const vector<int>& seq) { vector<int> r; for (int i = (int)seq.size() - 1; i >= 0; i--) r.push_back(ginv(seq[i])); return r; }
static void abel(const W& w, int& ex, int& ey) { ex = ey = 0; for (u8 l : w) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; } }

// ------------------------------------------------------------------ single-word canonical form
struct WCanon { W w; vector<int> seq; vector<vector<int>> stabs; int minlen = 0; bool ok = true; };
static size_t NTORUSCAP = 0;   // Round 34: words whose minimal level exceeded the torus-test level cap (treated as non-torus)
static WCanon wcanon(const W& s0, bool want_stab, size_t levelcap = 200000) {
  WCanon R; W a = s0; cyc_reduce(a);
  for (;;) {
    int d[4]; wh_deltas(a, d);
    int best = -1, bd = 0; for (int k = 0; k < 4; k++) if (d[k] < bd) { bd = d[k]; best = k; }
    if (best < 0) break;
    W a2 = gen_cyc(best, a);
    if (a2.size() >= a.size()) { fprintf(stderr, "delta mismatch\n"); exit(3); }
    a.swap(a2); R.seq.push_back(best);
  }
  R.minlen = (int)a.size();
  struct Node { W w; int par; int g; };
  vector<Node> V; map<W, int> seen; vector<M2> MQ;   // Round 35: MQ[q] = mu(path(q)), built incrementally
  V.push_back({a, -1, -1}); seen[canon_cyc(a)] = 0; MQ.push_back(I2);
  vector<array<int, 3>> cyc;
  for (size_t q = 0; q < V.size(); q++) {
    if (V.size() > levelcap) { R.ok = false; return R; }
    int d[4]; wh_deltas(V[q].w, d);
    for (int g = 0; g < 7; g++) {
      if (g < 4 && d[g] != 0) continue;
      W o = gen_cyc(g, V[q].w);
      if ((int)o.size() != R.minlen) continue;
      W c = canon_cyc(o);
      auto it = seen.find(c);
      if (it != seen.end()) { if (want_stab) cyc.push_back({(int)q, g, it->second}); continue; }
      seen[c] = (int)V.size(); V.push_back({o, (int)q, g}); MQ.push_back(mul(gmat(g), MQ[q]));
    }
  }
  auto path = [&](int q) { vector<int> p; while (V[q].par >= 0) { p.push_back(V[q].g); q = V[q].par; } reverse(p.begin(), p.end()); return p; };
  int bq = 0; W bw = canon_cyc(V[0].w);
  for (size_t q = 1; q < V.size(); q++) { W c = canon_cyc(V[q].w); if (c < bw) { bw = c; bq = (int)q; } }
  vector<int> pb = path(bq);
  for (int g : pb) R.seq.push_back(g);
  R.w = bw;
  if (want_stab) {
    vector<int> pbi = seq_inv(pb);
    set<string> seenm;
    M2 Mb = MQ[bq], Mbi = minv(MQ[bq]);
    for (auto& e : cyc) {
      // sigma = pb o (p_q2^-1 o g o p_q) o pb^-1 maps V[bq].w to itself (cyclic words up to inversion)
      // Round 35: its matrix Mb MQ[q2]^-1 G MQ[q] Mb^-1 is formed first; the sequence is built only for a new matrix
      // (exactly the elements the Round 34 code kept, in the same order; the matrix is re-checked against seq_mat)
      M2 m = mul(mul(mul(mul(Mb, minv(MQ[e[2]])), gmat(e[1])), MQ[e[0]]), Mbi);
      if (meq(m, I2)) continue;
      if (seenm.count(mstr(m))) continue;
      vector<int> s = pbi; for (int g : path(e[0])) s.push_back(g); s.push_back(e[1]);
      for (int g : seq_inv(path(e[2]))) s.push_back(g);
      for (int g : pb) s.push_back(g);
      if (!meq(seq_mat(s), m)) { fprintf(stderr, "stabiliser matrix mismatch\n"); exit(3); }
      seenm.insert(mstr(m));
      R.stabs.push_back(s);
    }
  }
  return R;
}

// Round 35: Whitehead-minimal length only (greedy reduction, no level search); equal to wcanon(...).minlen
static int wminlen(const W& s0) {
  W a = s0; cyc_reduce(a);
  for (;;) {
    int d[4]; wh_deltas(a, d);
    int best = -1, bd = 0; for (int k = 0; k < 4; k++) if (d[k] < bd) { bd = d[k]; best = k; }
    if (best < 0) break;
    a = gen_cyc(best, a);
  }
  return (int)a.size();
}
// torus test (Whitehead minimal form is x^P y^Q up to signed permutations, P, Q >= 2)
static bool is_torus(const W& w0) {
  WCanon C = wcanon(w0, false, 2000); if (!C.ok) return false;
  const W& w = C.w; int n = (int)w.size();
  int nsyl = 0; for (int i = 0; i < n; i++) if ((w[i] >> 1) != (w[(i + n - 1) % n] >> 1)) nsyl++;
  if (nsyl != 2) return false;
  int ex, ey; abel(w, ex, ey);
  return abs(ex) >= 2 && abs(ey) >= 2 && abs(ex) + abs(ey) == n;
}

// ------------------------------------------------------------------ exact positive decision: frozen-family search
// Bidirectional breadth-first search in the frozen family of w: states are cyclic words s (up to rotation and
// inversion), moves s -> cyc(rot_i(s) rot_j(w^e)) (the elementary AC moves that keep w), |s| <= L.  A path from
// a to b proves a ~ b^{+-1} in G_w (Lemma D(a)); not finding one proves nothing.
static int frozen_connect(const W& w, const W& a, const W& b, int L, size_t budget, vector<W>* path) {
  W ca = canon_cyc(a), cb = canon_cyc(b);
  if (ca == cb) { if (path) *path = {ca}; return 0; }
  W wi = inverse(w); int nw = (int)w.size();
  unordered_map<string, string> par[2]; vector<W> fr[2];
  par[0][w2s(ca)] = ""; par[1][w2s(cb)] = ""; fr[0] = {ca}; fr[1] = {cb};
  int depth[2] = {0, 0};
  while (!fr[0].empty() && !fr[1].empty()) {
    int sd = fr[0].size() <= fr[1].size() ? 0 : 1;
    vector<W> nx;
    for (auto& s : fr[sd]) {
      int ns = (int)s.size(); string ks = w2s(s);
      for (int e = 0; e < 2; e++) {
        const W& we = e ? wi : w;
        for (int i = 0; i < ns; i++) for (int j = 0; j < nw; j++) {
          W t; t.reserve(ns + nw);
          for (int q = 0; q < ns; q++) t.push_back(s[(i + q) % ns]);
          for (int q = 0; q < nw; q++) t.push_back(we[(j + q) % nw]);
          cyc_reduce(t);
          if (t.empty() || (int)t.size() > L) continue;
          W ct = canon_cyc(t); string k = w2s(ct);
          if (par[sd].count(k)) continue;
          par[sd][k] = ks;
          auto it = par[1 - sd].find(k);
          if (it != par[1 - sd].end()) {
            if (path) {
              vector<W> p0, p1; string cur = k;
              while (!cur.empty()) { p0.push_back(s2w(cur)); cur = par[sd][cur]; }
              cur = par[1 - sd][k];
              while (!cur.empty()) { p1.push_back(s2w(cur)); cur = par[1 - sd][cur]; }
              reverse(p0.begin(), p0.end()); for (auto& x : p1) p0.push_back(x);
              if (sd == 1) reverse(p0.begin(), p0.end());
              *path = p0;
            }
            return depth[0] + depth[1] + 1;
          }
          nx.push_back(ct);
          if (par[sd].size() > budget) return -1;
        }
      }
    }
    fr[sd].swap(nx); depth[sd]++;
  }
  return -1;
}

// all cyclic words s (up to rotation and inversion) reachable from a in the frozen family of w by the moves of
// frozen_connect with |s| <= L (at most budget states); each is conjugate to a^{+-1} in G_w.
static vector<W> frozen_family(const W& w, const W& a, int L, size_t budget) {
  W ca = canon_cyc(a); W wi = inverse(w); int nw = (int)w.size();
  unordered_set<string> seen; vector<W> out = {ca}; seen.insert(w2s(ca));
  for (size_t q = 0; q < out.size(); q++) {
    W s = out[q]; int ns = (int)s.size();
    for (int e = 0; e < 2; e++) {
      const W& we = e ? wi : w;
      for (int i = 0; i < ns; i++) for (int j = 0; j < nw; j++) {
        W t; t.reserve(ns + nw);
        for (int k = 0; k < ns; k++) t.push_back(s[(i + k) % ns]);
        for (int k = 0; k < nw; k++) t.push_back(we[(j + k) % nw]);
        cyc_reduce(t);
        if (t.empty() || (int)t.size() > L) continue;
        W ct = canon_cyc(t);
        if (!seen.insert(w2s(ct)).second) continue;
        out.push_back(ct);
        if (out.size() >= budget) return out;
      }
    }
  }
  return out;
}


// apply a generator sequence with a length cap on the intermediate (freely reduced) words; empty result = too long
static W apply_seq_cap(const vector<int>& seq, const W& s, size_t cap) { W o = s; for (int g : seq) { o = gen_subst(g, o); if (o.size() > cap) return W(); } cyc_reduce(o); return o; }
static size_t NMAXSKIP = 0;   // Round 37: states whose spawn was refused because the node cap (--maxnodes) was reached (a closure needs 0)
static int MCAP = 120;   // max length of the image of the old frozen relator in the new frame (states beyond are skipped)
// ------------------------------------------------------------------ reference group, frames
static vector<M2> REF;
static bool in_ref(const M2& m) { M2 a = pnorm(m); for (auto& e : REF) if (meq(pnorm(e), a)) return true; return false; }
static vector<M2> closure(vector<M2> gens, size_t limit) {
  vector<M2> el = {I2};
  for (size_t i = 0; i < el.size(); i++) for (auto& g : gens) {
    M2 p = mul(el[i], g); bool seen = false;
    for (auto& e : el) if (meq(e, p)) { seen = true; break; }
    if (!seen) { el.push_back(p); if (el.size() > limit) return el; }
  }
  return el;
}
static M2 dcoset(const M2& F) { M2 best = pnorm(F); bool first = true;
  for (auto& g : REF) { M2 c = pnorm(mul(g, F)); if (first || make_tuple(c.a, c.b, c.c, c.d) < make_tuple(best.a, best.b, best.c, best.d)) { best = c; first = false; } }
  return best; }

// ------------------------------------------------------------------ classes with stabilisers
struct Cls { W w; int wl; vector<vector<int>> stabs; bool torus = false; };
static vector<Cls> CL; static map<W, int> CLID;
static int get_class(const W& cw, int minlen) {
  auto it = CLID.find(cw);
  if (it != CLID.end()) return it->second;
  int id = (int)CL.size(); CLID[cw] = id; Cls K; K.w = cw; K.wl = minlen; K.torus = is_torus(cw);
  WCanon C2 = wcanon(cw, true);
  for (auto& sg : C2.stabs) { vector<int> s2 = C2.seq; for (int g : sg) s2.push_back(g); for (int g : seq_inv(C2.seq)) s2.push_back(g);
    W chk = apply_seq(s2, cw); if (canon_cyc(chk) != cw) { fprintf(stderr, "stabiliser check failed\n"); exit(3); } K.stabs.push_back(s2); }
  CL.push_back(K); return id;
}
// canonical form of s under the group generated by Stab(W) (orbit BFS, capped): returns the least cyclic word and
// the matrix mu(tau) of the automorphism tau with tau(s) = that word (so the frame becomes F mu(tau)^-1).
static int STABCAP = 64, STABLEN = 80;
static bool NOTORUSGIVEN = false;   // --notorusgiven (Round 34): skip given start states whose frozen relator is a torus word
static bool TORUS_NOSTAB = true;   // Round 34: states of torus re-entry nodes are recorded by canon_cyc only (no Stab orbit;
                                   // exact, it only forgoes identifying Stab-related states; the Stab orbits of x^P y^2 made
                                   // the re-entry searches slow)
static pair<W, M2> stab_canon(const Cls& K, const W& s, vector<int>* oseq = nullptr) {
  W c0 = canon_cyc(s);
  if (oseq) oseq->clear();
  if (K.stabs.empty()) return {c0, I2};
  if (TORUS_NOSTAB && K.torus) return {c0, I2};
  vector<pair<W, M2>> orb = {{c0, I2}}; set<W> seen = {c0}; vector<pair<int, int>> how = {{-1, -1}};   // Round 35: (parent, stab index)
  for (size_t q = 0; q < orb.size() && (int)orb.size() < STABCAP; q++) for (size_t si = 0; si < K.stabs.size(); si++) { auto& sg = K.stabs[si];
    W t = orb[q].first; bool big = false;
    for (int g : sg) { t = gen_subst(g, t); if ((int)t.size() > 4 * STABLEN) { big = true; break; } }
    if (big) continue;
    cyc_reduce(t); t = canon_cyc(t); if ((int)t.size() > STABLEN) continue;
    if (seen.insert(t).second) { orb.push_back({t, mul(seq_mat(sg), orb[q].second)}); how.push_back({(int)q, (int)si}); }
  }
  size_t b = 0; for (size_t i = 1; i < orb.size(); i++) if (orb[i].first.size() < orb[b].first.size() || (orb[i].first.size() == orb[b].first.size() && orb[i].first < orb[b].first)) b = i;
  if (oseq) { vector<int> chain; for (int q = (int)b; how[q].first >= 0; q = how[q].first) chain.push_back(how[q].second);
    reverse(chain.begin(), chain.end()); for (int si : chain) for (int g : K.stabs[si]) oseq->push_back(g); }
  return orb[b];
}

// ------------------------------------------------------------------ torus type and hidden reflection
struct TorusInfo { bool torus = false; int P = 0, Q = 0; M2 mu = I2; };
static size_t TORUSLEVELCAP = 400;
static TorusInfo torus_info(const W& t) {
  // a torus word x^P y^Q has a minimal level of O(P + Q) words (checked: at most 84 words, and <= 4(P+Q), for 2 <= Q <= P <= 41; run with LEVELCHECK=1),
  // so a level of more than TORUSLEVELCAP words certifies a non-torus word; this avoids 200000-word level searches
  // for every state of some families (Round 34)
  TorusInfo R; WCanon C = wcanon(t, false, TORUSLEVELCAP); if (!C.ok) { NTORUSCAP++; return R; }
  const W& w = C.w; int n = (int)w.size();
  int nsyl = 0; for (int i = 0; i < n; i++) if ((w[i] >> 1) != (w[(i + n - 1) % n] >> 1)) nsyl++;
  if (nsyl != 2) return R;
  int ex, ey; abel(w, ex, ey);
  if (!(abs(ex) >= 2 && abs(ey) >= 2 && abs(ex) + abs(ey) == n)) return R;
  // canonical form is x^P y^Q with P >= Q (least cyclic word); check
  W st; for (int i = 0; i < abs(ex); i++) st.push_back(0); for (int i = 0; i < abs(ey); i++) st.push_back(2);
  if (canon_cyc(st) != w || ex < ey) { fprintf(stderr, "torus canonical form unexpected: %s\n", w2s(w).c_str()); exit(3); }
  { W chk = apply_seq(C.seq, t); if (canon_cyc(chk) != w) { fprintf(stderr, "torus normalisation check failed\n"); exit(3); } }
  R.torus = true; R.P = ex; R.Q = ey; R.mu = seq_mat(C.seq); return R;
}
// Round 36: fast torus test with the same answer as torus_info(t).torus.  The greedy Whitehead reduction of t lands on the
// minimal level of its Aut-class (Whitehead), the level graph is undirected (every move has its inverse in the move set), so
// torus_info's level BFS from the greedy word reaches the level of x^P y^Q (and calls t torus) iff the greedy word lies in the
// precomputed level of some x^P y^Q, P >= Q >= 2, P + Q <= TLEVELMAX (levels of more than TORUSLEVELCAP words are left out,
// exactly as torus_info leaves them out).
static unordered_set<string> TLEVELS; static int TLEVELMAX = 0; static size_t TLEVELBIG = 0;
static void init_tlevels(int maxlen) {
  for (int P = 2; P <= maxlen; P++) for (int Q = 2; Q <= P && P + Q <= maxlen; Q++) {
    W w; for (int i = 0; i < P; i++) w.push_back(0); for (int i = 0; i < Q; i++) w.push_back(2);
    vector<W> V = {w}; set<W> seen = {canon_cyc(w)};
    for (size_t q = 0; q < V.size(); q++) { int d[4]; wh_deltas(V[q], d); for (int g = 0; g < 7; g++) { if (g < 4 && d[g] != 0) continue; W o = gen_cyc(g, V[q]); if (o.size() != w.size()) continue; if (seen.insert(canon_cyc(o)).second) V.push_back(o); } }
    if (V.size() > TORUSLEVELCAP) { TLEVELBIG++; continue; }
    for (auto& c : seen) TLEVELS.insert(w2s(c));
  }
  TLEVELMAX = maxlen;
}
static bool fast_is_torus(const W& t, int* wl) {
  W a = t; cyc_reduce(a);
  for (;;) { int d[4]; wh_deltas(a, d); int best = -1, bd = 0; for (int k = 0; k < 4; k++) if (d[k] < bd) { bd = d[k]; best = k; } if (best < 0) break; a = gen_cyc(best, a); }
  if (wl) *wl = (int)a.size();
  if ((int)a.size() > TLEVELMAX) { fprintf(stderr, "fast torus test: word longer than the precomputed levels\n"); exit(3); }
  return TLEVELS.count(w2s(canon_cyc(a))) > 0;
}
// R_U(t) for a T(2,P) relator t in a state with frame F
static M2 refl_U(const TorusInfo& T, const M2& F) {
  M2 B0 = {1, -T.P, 0, -1};
  M2 loc = mul(mul(minv(T.mu), B0), T.mu);
  return mul(mul(F, loc), minv(F));
}

// ------------------------------------------------------------------ Round 34: hub readings and Lemma-S partners
// For a Whitehead-minimal cyclic word cw: every reading cw ~ psi(H(A,B,e)), H(A,B,e) = x^A y x^B y^-e, |e| >= 2, found
// on the minimal level (all words of length |cw| reachable by length-preserving Whitehead maps and signed permutations),
// and the unimodular T(2,.) Lemma-S partners in cw's own coordinates with their local reflections.
struct HubP { int A, B, e, a, kind; W t; int P; M2 loc; };   // kind 0: t = psi(x^a Y X^B Y), 1: t' = psi(x^(a+A) y^-(e+1))
static W powx(int k) { W w; for (int i = 0; i < abs(k); i++) w.push_back(k > 0 ? 0 : 1); return w; }
static W powy(int k) { W w; for (int i = 0; i < abs(k); i++) w.push_back(k > 0 ? 2 : 3); return w; }
static W cat(const vector<W>& ws) { W o; for (auto& w : ws) o.insert(o.end(), w.begin(), w.end()); return o; }
static size_t NHUBCHECKFAIL = 0;
static vector<HubP> hub_partners(const W& cw) {
  vector<HubP> out; int L0 = (int)cw.size();
  if (L0 < 6) return out;
  struct Nd { W w; int par; int g; };
  vector<Nd> V; map<W, int> seen;
  V.push_back({cw, -1, -1}); seen[canon_cyc(cw)] = 0;
  for (size_t q = 0; q < V.size(); q++) {
    if (V.size() > 20000) break;
    int d[4]; wh_deltas(V[q].w, d);
    for (int g = 0; g < 7; g++) {
      if (g < 4 && d[g] != 0) continue;
      W o = gen_cyc(g, V[q].w);
      if ((int)o.size() != L0) continue;
      W c = canon_cyc(o);
      if (seen.count(c)) continue;
      seen[c] = (int)V.size(); V.push_back({o, (int)q, g});
    }
  }
  auto path = [&](int q) { vector<int> p; while (V[q].par >= 0) { p.push_back(V[q].g); q = V[q].par; } reverse(p.begin(), p.end()); return p; };
  set<pair<int, W>> done; set<array<int, 3>> rdone;
  W ccw = canon_cyc(cw);
  for (size_t q = 0; q < V.size(); q++) {
    for (int inv_ = 0; inv_ < 2; inv_++) {
      W v = inv_ ? inverse(V[q].w) : V[q].w; int n = (int)v.size();
      for (int i = 0; i < n; i++) {
        W r = rotate_to(v, i);
        // syllables
        vector<pair<u8, int>> syl;
        for (int k = 0; k < n; k++) { if (syl.empty() || syl.back().first != r[k]) syl.push_back({r[k], 1}); else syl.back().second++; }
        if (syl.size() != 4) continue;
        if ((syl[0].first >> 1) != 0 || (syl[1].first >> 1) != 1 || (syl[2].first >> 1) != 0 || (syl[3].first >> 1) != 1) continue;
        if (syl[1].second != 1) continue;
        int A = syl[0].first == 0 ? syl[0].second : -syl[0].second;
        int B = syl[2].first == 0 ? syl[2].second : -syl[2].second;
        bool flip = syl[1].first == 3;
        int f = syl[3].first == 2 ? syl[3].second : -syl[3].second;
        if (flip) f = -f;
        int e = -f;
        if (abs(e) < 2) continue;
        if (!rdone.insert({A, B, e}).second) continue;
        W stdw = cat({powx(A), powy(1), powx(B), powy(-e)});
        vector<int> psi; if (flip) psi.push_back(6);
        for (int g : seq_inv(path((int)q))) psi.push_back(g);
        { W chk = apply_seq(psi, stdw); if (canon_cyc(chk) != ccw) { NHUBCHECKFAIL++; continue; } }
        for (int sgn = -1; sgn <= 1; sgn += 2) {
          int num = sgn + 2 * (A + B);
          if (num % (e - 1) != 0) continue;
          int a = B + num / (e - 1);
          if (((a + B) % 2 + 2) % 2 == 0 || abs(a + B) < 3) continue;
          for (int kind = 0; kind < 2; kind++) {
            W ts;
            if (kind == 0) ts = cat({powx(a), powy(-1), powx(-B), powy(-1)});
            else { int aa = a + A, ee = e + 1; if (abs(aa) != 2 || abs(ee) < 3) continue; ts = cat({powx(aa), powy(-ee)}); }
            W t = apply_seq(psi, ts);
            TorusInfo T = torus_info(t);
            if (!T.torus || T.Q != 2) { NHUBCHECKFAIL++; continue; }
            if (kind == 0 && T.P != abs(a + B)) { NHUBCHECKFAIL++; continue; }
            W ct = canon_cyc(t);
            if (!done.insert({kind, ct}).second) continue;
            M2 B0 = {1, -T.P, 0, -1};
            out.push_back({A, B, e, a, kind, ct, T.P, mul(mul(minv(T.mu), B0), T.mu)});
          }
        }
      }
    }
  }
  return out;
}

// Cyclically reduced syllable length of the image of a cyclic word in Gbar = Z/P * Z/Q (x -> generator of order P,
// y -> generator of order Q).  For a torus relator x^P y^Q, G = <x,y | x^P y^Q> maps onto Gbar (quotient by the centre),
// and conjugate elements of G (or an element and its inverse) have images of equal cyclic syllable length in the free
// product, so different lengths prove t not conjugate to s^{+-1} in G (exact negative membership test for torus
// frozen relators; the full R26 key adds the necklace itself and chi).
static int gbar_len(const W& s, int P, int Q) {
  auto md = [&](int ty, int e) { int m = ty == 0 ? P : Q; return ((e % m) + m) % m; };
  vector<pair<int, int>> st;
  for (u8 l : s) {
    int ty = l >> 1, e = (l & 1) ? -1 : 1;
    if (!st.empty() && st.back().first == ty) { int e2 = md(ty, st.back().second + e); if (e2 == 0) st.pop_back(); else st.back().second = e2; }
    else st.push_back({ty, md(ty, e)});
  }
  while (st.size() >= 2 && st.front().first == st.back().first) {
    int e2 = md(st.front().first, st.front().second + st.back().second); st.pop_back();
    if (e2 == 0) st.erase(st.begin()); else st.front().second = e2;
  }
  return (int)st.size();
}

// ------------------------------------------------------------------ Round 36: exact torus families
// G = <x,y | x^P y^Q> = <x> *_{x^P = y^-Q} <y>, z = x^P central, Gbar = G/<z> = Z/P * Z/Q, chi = Q e_x - P e_y (chi(z) = PQ).
// Lemma K (R30, Lean isConj_of_isConj_quotient): s ~ s' in G iff the Gbar images are conjugate and chi(s) = chi(s').
// Conjugacy in the free product Gbar: cyclically reduced normal forms (alternating syllables x^a, y^b, 0<a<P, 0<b<Q)
// agree up to rotation (external, standard: Magnus-Karrass-Solitar Thm 4.2, Lyndon-Schupp IV.1.4).
// Lemma E (Round 36, research/round-36-torus.md section 1): if the cyclic normal form N = (a1,b1,...,an,bn) of s has length
// 2n >= 2, the cyclically reduced cyclic words s' with s' ~ s in G are exactly the cyclic words B1 B2 ... B2n with
// B(2i-1) an x-block of value x^ai, B(2i) a y-block of value y^bi (a block of type t and value g: a freely reduced word that
// begins and ends with a letter of type t and represents g in Gbar) and sum chi(Bi) = chi(s).  For a state of the AC class
// of a balanced presentation of the trivial group 2n >= 2 always holds (the abelianised determinant would be a multiple of P or Q).
struct GSyl { int t, r; };
static vector<GSyl> gbar_nf(const W& s, int P, int Q) {
  vector<GSyl> st;
  for (u8 l : s) {
    int t = l >> 1, e = (l & 1) ? -1 : 1, m = t == 0 ? P : Q;
    if (!st.empty() && st.back().t == t) { int r = ((st.back().r + e) % m + m) % m; if (r == 0) st.pop_back(); else st.back().r = r; }
    else st.push_back({t, ((e % m) + m) % m});
  }
  return st;
}
static vector<GSyl> gbar_cnf(const W& s, int P, int Q) {
  vector<GSyl> st = gbar_nf(s, P, Q);
  deque<GSyl> d(st.begin(), st.end());
  while (d.size() >= 2 && d.front().t == d.back().t) {
    int m = d.front().t == 0 ? P : Q; int r = (d.front().r + d.back().r) % m; d.pop_back();
    if (r == 0) d.pop_front(); else d.front().r = r;
  }
  return vector<GSyl>(d.begin(), d.end());
}
static vector<GSyl> gbar_inv(const vector<GSyl>& c, int P, int Q) {
  vector<GSyl> o; for (int i = (int)c.size() - 1; i >= 0; i--) { int m = c[i].t == 0 ? P : Q; o.push_back({c[i].t, m - c[i].r}); } return o;
}
static int chi_of(const W& s, int P, int Q) { int ex, ey; abel(s, ex, ey); return Q * ex - P * ey; }
static string neck_str(const vector<GSyl>& c) {
  int n = (int)c.size(); vector<int> v(n); for (int i = 0; i < n; i++) v[i] = c[i].t * 4096 + c[i].r;
  vector<int> best = v; for (int k = 1; k < n; k++) { vector<int> r(n); for (int i = 0; i < n; i++) r[i] = v[(i + k) % n]; if (r < best) best = r; }
  string o; for (int x : best) { o += (x >= 4096 ? 'y' : 'x'); o += to_string(x % 4096); } return o;
}
// family key of a state (x^P y^Q, s): Fam = {s' : s' ~ s^{+-1} in G} = {s' : key(s') = key(s)} (Lemma K both ways)
static string torus_famkey(const W& s0, int P, int Q) {
  W s = s0; cyc_reduce(s);
  vector<GSyl> c = gbar_cnf(s, P, Q); int chi = chi_of(s, P, Q);
  string k1 = neck_str(c) + "|" + to_string(chi), k2 = neck_str(gbar_inv(c, P, Q)) + "|" + to_string(-chi);
  return to_string(P) + "," + to_string(Q) + ":" + min(k1, k2);
}
struct TBlock { W w; int chi; };
// all freely reduced words of length <= maxlen that begin and end with a letter of type t0 and represent the syllable
// (t0, r0) (r0 != 0) in Gbar; DFS over reduced words with the exact Gbar syllable stack, pruned by a lower bound on the
// letters still needed (every syllable above the bottom must be cancelled: >= min(r, m-r) letters of its type each).
static void gen_blocks(int t0, int r0, int maxlen, int P, int Q, vector<TBlock>& out) {
  W w; vector<GSyl> st;
  auto cst = [&](int t, int r) { int m = t == 0 ? P : Q; r = ((r % m) + m) % m; return min(r, m - r); };
  auto need = [&]() -> int {
    if (st.empty()) return cst(t0, r0);
    int s = 0;
    if (st[0].t == t0) { for (size_t j = 1; j < st.size(); j++) s += cst(st[j].t, st[j].r); s += cst(t0, r0 - st[0].r); }
    else { for (auto& g : st) s += cst(g.t, g.r); s += cst(t0, r0); }
    return s;
  };
  function<void(int)> rec = [&](int chi) {
    int len = (int)w.size();
    if (len > 0 && (w.back() >> 1) == t0 && st.size() == 1 && st[0].t == t0 && st[0].r == r0) out.push_back({w, chi});
    if (len >= maxlen) return;
    for (u8 l = 0; l < 4; l++) {
      if (len == 0 && (l >> 1) != t0) continue;
      if (len > 0 && l == INV(w.back())) continue;
      int t = l >> 1, e = (l & 1) ? -1 : 1, m = t == 0 ? P : Q;
      GSyl saved{-1, -1}; int act;
      if (!st.empty() && st.back().t == t) { saved = st.back(); int r = ((saved.r + e) % m + m) % m; if (r == 0) { st.pop_back(); act = 2; } else { st.back().r = r; act = 1; } }
      else { st.push_back({t, ((e % m) + m) % m}); act = 0; }
      w.push_back(l);
      if (need() <= maxlen - len - 1) rec(chi + (t == 0 ? Q * e : -P * e));
      w.pop_back();
      if (act == 0) st.pop_back(); else if (act == 1) st.back() = saved; else st.push_back(saved);
    }
  };
  rec(0);
}
// packed cyclic word (2 bits per letter, length in the top byte); words of length <= 56
typedef __uint128_t K128;
static K128 pack_w(const W& w) { K128 k = 0; for (size_t i = 0; i < w.size(); i++) k |= (K128)w[i] << (2 * i); k |= (K128)w.size() << 120; return k; }
static W unpack_w(K128 k) { int n = (int)(k >> 120); W w(n); for (int i = 0; i < n; i++) w[i] = (u8)((k >> (2 * i)) & 3); return w; }

// ---------------------------------------------------------------- Round 38 (track coverage): fast frozen-family BFS
// A = rot_i(s), B = rot_j(W^e) are freely reduced (rotations of cyclically reduced words).  k1 = cancellation at the junction A|B,
// k2 = cancellation at the cyclic junction (end of B | start of A) afterwards.  If k1 < min(|A|,|B|) and k2 < min(|A|-k1, |B|-k1), the
// cyclically reduced word is A[k2 .. |A|-k1) B[k1 .. |B|-k2) of length |A| + |B| - 2(k1 + k2): the two junctions are not inverse
// pairs (maximality of k1, k2) and both pieces are subwords of freely reduced words.  Otherwise the general cyc_reduce is used.
struct KH128 { size_t operator()(const K128& k) const { u64 a = (u64)k, b = (u64)(k >> 64); u64 h = a * 0x9E3779B97F4A7C15ULL; h ^= b + 0x632BE59BD9B4E019ULL + (h << 6) + (h >> 2); return (size_t)(h ^ (h >> 31)); } };
static size_t BFSFAST_FALLBACK = 0;
// canonical cyclic form (least rotation of the word or of its inverse, as canon_cyc) of t[0..n), packed as pack_w; n <= 60
static inline size_t least_rot_raw(const u8* s, int n) {
  int i = 0, j = 1, k = 0; if (n <= 1) return 0;
  while (i < n && j < n && k < n) { u8 a = s[(i + k) % n], b = s[(j + k) % n]; if (a == b) { k++; continue; } if (a > b) i = i + k + 1; else j = j + k + 1; if (i == j) j++; k = 0; }
  return (size_t)min(i, j);
}
static inline K128 canon_pack_raw(const u8* t, int n, u8* rot) {
  u8 iv[64]; for (int k = 0; k < n; k++) iv[k] = INV(t[n - 1 - k]);
  size_t r1 = least_rot_raw(t, n), r2 = least_rot_raw(iv, n);
  int c = 0; for (int k = 0; k < n && c == 0; k++) { u8 a = t[(r1 + k) % n], b = iv[(r2 + k) % n]; if (a != b) c = a < b ? -1 : 1; }
  const u8* src = c <= 0 ? t : iv; size_t r = c <= 0 ? r1 : r2;
  K128 key = 0; for (int k = 0; k < n; k++) { u8 l = src[(r + k) % n]; rot[k] = l; key |= (K128)l << (2 * k); } key |= (K128)n << 120;
  return key;
}
static vector<W> frozen_family_fast(const W& w, const W& a, int L, size_t budget) {
  W ca = canon_cyc(a);
  if (L > 60 || (int)ca.size() > 60 || w.size() > 60) return frozen_family(w, a, L, budget);   // K128 packing holds at most 60 letters
  W wi = inverse(w); int nw = (int)w.size();
  W ww[2]; for (int e = 0; e < 2; e++) { const W& we = e ? wi : w; ww[e].resize(2 * nw); for (int y = 0; y < 2 * nw; y++) ww[e][y] = we[y % nw]; }
  unordered_set<K128, KH128> seen; seen.reserve(4096); vector<W> out = {ca}; seen.insert(pack_w(ca));
  W t; t.reserve(256); W ss; ss.reserve(256);
  for (size_t q = 0; q < out.size(); q++) {
    const W s = out[q]; int ns = (int)s.size();
    ss.resize(2 * ns); for (int x = 0; x < 2 * ns; x++) ss[x] = s[x % ns];
    int m = min(ns, nw);
    for (int e = 0; e < 2; e++) {
      const u8* B0 = ww[e].data();
      for (int i = 0; i < ns; i++) for (int j = 0; j < nw; j++) {
        // A[x] = ss[i + x] (x < ns), B[y] = B0[j + y] (y < nw)
        int k1 = 0; while (k1 < m && ss[i + ns - 1 - k1] == INV(B0[j + k1])) k1++;
        bool general = k1 >= m; int k2 = 0;
        if (!general) { int m2 = min(ns - k1, nw - k1); while (k2 < m2 && ss[i + k2] == INV(B0[j + nw - 1 - k2])) k2++; if (k2 >= m2) general = true; }
        if (!general) {
          if (ns + nw - 2 * (k1 + k2) > L) continue;
          t.clear();
          for (int x = k2; x < ns - k1; x++) t.push_back(ss[i + x]);
          for (int y = k1; y < nw - k2; y++) t.push_back(B0[j + y]);
        } else {
          BFSFAST_FALLBACK++;
          t.clear();
          for (int x = 0; x < ns; x++) t.push_back(ss[i + x]);
          for (int y = 0; y < nw; y++) t.push_back(B0[j + y]);
          cyc_reduce(t);
          if (t.empty() || (int)t.size() > L) continue;
        }
        u8 rot[64]; K128 key = canon_pack_raw(t.data(), (int)t.size(), rot);
        if (!seen.insert(key).second) continue;
        out.emplace_back(rot, rot + t.size());
        if (out.size() >= budget) return out;
      }
    }
  }
  return out;
}
// ---------------------------------------------------------------- Round 38: undirected frozen-family BFS
// The move s -> cyc(rot_i(s) rot_j(W^e)) is not symmetric when the relator is swallowed: if rot(X) = Y v^{-1}... more precisely if
// a forward move X -> z cancels the whole rotation v of W^{+-1}, then z = cyc_reduce(Y) with Y = q Z q^{-1}, and z -> X is not a
// forward move when q is non-empty (the length jumps by |W| + 2|q|) or when X is the inverse of a proper subword of a rotation of
// W^{+-1}.  Every forward move is an AC move, and so is its inverse, so the family's graph is undirected.  frozen_family_sym searches
// the undirected graph inside the cap: neighbours of z are F(z) (forward moves), B(z) = {q Z q^{-1} v : Z a rotation of z, q non-empty
// with q Z q^{-1} freely reduced, v a rotation of W^{+-1}, cyclically reduced as written, length |z| + 2|q| + |W| <= cap}, and
// C(z) = {X : X^{-1} a proper prefix u of a rotation u Y of W^{+-1}, X cyclically reduced, cyc_reduce(Y) = z}.
// Claim (research/round-38-coverage.md, Lemma 1): for every cyclically reduced X with a forward move X -> z, either z -> X is a
// forward move, or X is in B(z) or C(z).  So the search returns the component of s in the undirected graph restricted to words <= cap.
struct RevTab { unordered_map<K128, vector<W>, KH128> m; };
static map<W, RevTab*> REVTABS;
static RevTab* rev_table(const W& w) {
  auto it = REVTABS.find(w); if (it != REVTABS.end()) return it->second;
  // bounded cache (one table is ~2|W|^2 entries; an unbounded cache over ~80k classes exhausted the 3 GB limit in the first u26 run)
  if (REVTABS.size() >= 500) { for (auto& kv : REVTABS) delete kv.second; REVTABS.clear(); }
  RevTab* T = new RevTab(); int nw = (int)w.size(); W wi = inverse(w);
  for (int e = 0; e < 2; e++) { const W& we = e ? wi : w;
    for (int j = 0; j < nw; j++) { W rot(nw); for (int k = 0; k < nw; k++) rot[k] = we[(j + k) % nw];
      for (int l = 1; l < nw; l++) { W u(rot.begin(), rot.begin() + l); W X = inverse(u);
        if (X.size() >= 2 && X.front() == INV(X.back())) continue;
        W Y(rot.begin() + l, rot.end()); cyc_reduce(Y); if (Y.empty()) continue;
        T->m[pack_w(canon_cyc(Y))].push_back(canon_cyc(X)); } } }
  REVTABS[w] = T; return T;
}
static size_t NSYM_B = 0, NSYM_C = 0;   // states first reached by a B- or C-type (reverse) move
static size_t NSYMLONG1 = 0, NSYMLONG2 = 0;   // Round 39: start words longer than 60 (singleton balls / directed fallback)
static vector<W> frozen_family_sym(const W& w, const W& a, int L, size_t budget) {
  W ca = canon_cyc(a); int nw = (int)w.size();
  // Round 39: a start word longer than 60 letters (K128 packing limit).  If |s| > L + |W| no move of any type reaches a word of length
  // <= L (a forward move changes the length by at most |W|, B-moves lengthen), so the ball is {s} exactly; otherwise fall back to the
  // directed search (counted; did not occur in the runs reported).
  if ((int)ca.size() > 60 && L <= 60 && nw <= 60) { if ((int)ca.size() > L + nw) { NSYMLONG1++; return {ca}; } NSYMLONG2++; return frozen_family(w, a, L, budget); }
  if (L > 60 || (int)ca.size() > 60 || nw > 60) { fprintf(stderr, "frozen_family_sym: words longer than 60\n"); exit(3); }
  RevTab* RT = rev_table(w);
  W wi = inverse(w);
  W ww[2]; for (int e = 0; e < 2; e++) { const W& we = e ? wi : w; ww[e].resize(2 * nw); for (int y = 0; y < 2 * nw; y++) ww[e][y] = we[y % nw]; }
  unordered_set<K128, KH128> seen; seen.reserve(4096); vector<W> out = {ca}; seen.insert(pack_w(ca));
  W t; t.reserve(256); W ss; ss.reserve(256);
  auto add = [&](const W& x, int kind) -> bool {   // x cyclically reduced; returns true when the budget is reached
    u8 rot[64]; K128 key = canon_pack_raw(x.data(), (int)x.size(), rot);
    if (!seen.insert(key).second) return false;
    out.emplace_back(rot, rot + x.size()); if (kind == 1) NSYM_B++; else if (kind == 2) NSYM_C++;
    return out.size() >= budget;
  };
  vector<W> qs;   // freely reduced words q, by increasing length, generated on demand
  for (size_t qi = 0; qi < out.size(); qi++) {
    const W s = out[qi]; int ns = (int)s.size();
    ss.resize(2 * ns); for (int x = 0; x < 2 * ns; x++) ss[x] = s[x % ns];
    int m = min(ns, nw);
    // forward moves (exactly as frozen_family_fast)
    for (int e = 0; e < 2; e++) {
      const u8* B0 = ww[e].data();
      for (int i = 0; i < ns; i++) for (int j = 0; j < nw; j++) {
        int k1 = 0; while (k1 < m && ss[i + ns - 1 - k1] == INV(B0[j + k1])) k1++;
        bool general = k1 >= m; int k2 = 0;
        if (!general) { int m2 = min(ns - k1, nw - k1); while (k2 < m2 && ss[i + k2] == INV(B0[j + nw - 1 - k2])) k2++; if (k2 >= m2) general = true; }
        if (!general) {
          if (ns + nw - 2 * (k1 + k2) > L) continue;
          t.clear(); for (int x = k2; x < ns - k1; x++) t.push_back(ss[i + x]); for (int y = k1; y < nw - k2; y++) t.push_back(B0[j + y]);
        } else {
          t.clear(); for (int x = 0; x < ns; x++) t.push_back(ss[i + x]); for (int y = 0; y < nw; y++) t.push_back(B0[j + y]);
          cyc_reduce(t); if (t.empty() || (int)t.size() > L) continue;
        }
        if (add(t, 0)) return out;
      }
    }
    // B-type reverse moves: q Z q^{-1} v, |q| >= 1
    int Qmax = (L - ns - nw) / 2;
    if (Qmax >= 1) {
      // all freely reduced q of length 1..Qmax (DFS)
      vector<W> Q; W cur;
      function<void()> gen = [&]() { if (!cur.empty()) Q.push_back(cur); if ((int)cur.size() == Qmax) return;
        for (u8 l = 0; l < 4; l++) { if (!cur.empty() && l == INV(cur.back())) continue; cur.push_back(l); gen(); cur.pop_back(); } };
      gen();
      for (int i = 0; i < ns; i++) {   // Z = rotation of s starting at i
        u8 z0 = ss[i], zl = ss[i + ns - 1];
        for (auto& q : Q) {
          if (q.back() == INV(z0) || q.back() == zl) continue;   // q Z q^{-1} freely reduced
          for (int e = 0; e < 2; e++) { const u8* B0 = ww[e].data();
            for (int j = 0; j < nw; j++) {
              if (q[0] == B0[j] || B0[j + nw - 1] == INV(q[0])) continue;   // cyclically reduced as written
              t.clear(); for (u8 l : q) t.push_back(l); for (int x = 0; x < ns; x++) t.push_back(ss[i + x]);
              for (int k = (int)q.size() - 1; k >= 0; k--) t.push_back(INV(q[k])); for (int y = 0; y < nw; y++) t.push_back(B0[j + y]);
              if (add(t, 1)) return out;
            } } } }
    }
    // C-type reverse moves (table lookup)
    { auto it = RT->m.find(pack_w(s)); if (it != RT->m.end()) for (auto& X : it->second) if ((int)X.size() <= L) { if (add(X, 2)) return out; } }
  }
  return out;
}
// ---------------------------------------------------------------- Round 39: undirected frozen_connect
// Neighbours of s in the undirected frozen graph of w inside cap L (the same three move types as frozen_family_sym, generated by the
// same code): returns canonical keys and canonical words.
static void sym_neighbours(const W& w, const W ww[2], RevTab* RT, const W& s, int L, vector<pair<K128, W>>& nb) {
  nb.clear(); int ns = (int)s.size(), nw = (int)w.size();
  W ss(2 * ns); for (int x = 0; x < 2 * ns; x++) ss[x] = s[x % ns];
  int m = min(ns, nw); W t; t.reserve(256);
  auto add = [&](const W& x) { u8 rot[64]; K128 key = canon_pack_raw(x.data(), (int)x.size(), rot); nb.push_back({key, W(rot, rot + x.size())}); };
  for (int e = 0; e < 2; e++) {   // forward moves
    const u8* B0 = ww[e].data();
    for (int i = 0; i < ns; i++) for (int j = 0; j < nw; j++) {
      int k1 = 0; while (k1 < m && ss[i + ns - 1 - k1] == INV(B0[j + k1])) k1++;
      bool general = k1 >= m; int k2 = 0;
      if (!general) { int m2 = min(ns - k1, nw - k1); while (k2 < m2 && ss[i + k2] == INV(B0[j + nw - 1 - k2])) k2++; if (k2 >= m2) general = true; }
      if (!general) {
        if (ns + nw - 2 * (k1 + k2) > L) continue;
        t.clear(); for (int x = k2; x < ns - k1; x++) t.push_back(ss[i + x]); for (int y = k1; y < nw - k2; y++) t.push_back(B0[j + y]);
      } else {
        t.clear(); for (int x = 0; x < ns; x++) t.push_back(ss[i + x]); for (int y = 0; y < nw; y++) t.push_back(B0[j + y]);
        cyc_reduce(t); if (t.empty() || (int)t.size() > L) continue;
      }
      add(t);
    }
  }
  int Qmax = (L - ns - nw) / 2;   // B-moves q Z q^{-1} v, 1 <= |q| <= Qmax
  if (Qmax >= 1) {
    vector<W> Q; W cur;
    function<void()> gen = [&]() { if (!cur.empty()) Q.push_back(cur); if ((int)cur.size() == Qmax) return;
      for (u8 l = 0; l < 4; l++) { if (!cur.empty() && l == INV(cur.back())) continue; cur.push_back(l); gen(); cur.pop_back(); } };
    gen();
    for (int i = 0; i < ns; i++) { u8 z0 = ss[i], zl = ss[i + ns - 1];
      for (auto& q : Q) { if (q.back() == INV(z0) || q.back() == zl) continue;
        for (int e = 0; e < 2; e++) { const u8* B0 = ww[e].data();
          for (int j = 0; j < nw; j++) {
            if (q[0] == B0[j] || B0[j + nw - 1] == INV(q[0])) continue;
            t.clear(); for (u8 l : q) t.push_back(l); for (int x = 0; x < ns; x++) t.push_back(ss[i + x]);
            for (int k = (int)q.size() - 1; k >= 0; k--) t.push_back(INV(q[k])); for (int y = 0; y < nw; y++) t.push_back(B0[j + y]);
            add(t);
          } } } }
  }
  { auto it = RT->m.find(pack_w(s)); if (it != RT->m.end()) for (auto& X : it->second) if ((int)X.size() <= L) add(X); }   // (D') moves
}
static size_t NCONNSYM = 0, NCONNSYMFOUND = 0, NCONNSYMFALLBACK = 0;
// Bidirectional breadth-first search in the undirected frozen graph of w (words of length <= L; at most budget states per side).
// Returns the length of a path from a to b (canonical cyclic words up to inversion), or -1.  A path proves a ~ b^{+-1} in G_w.
static int frozen_connect(const W& w, const W& a, const W& b, int L, size_t budget, vector<W>* path);
static int frozen_connect_sym(const W& w, const W& a, const W& b, int L, size_t budget, vector<W>* path) {
  W ca = canon_cyc(a), cb = canon_cyc(b); NCONNSYM++;
  if (ca == cb) { if (path) *path = {ca}; NCONNSYMFOUND++; return 0; }
  if (L > 60 || (int)ca.size() > 60 || (int)cb.size() > 60 || (int)w.size() > 60) { NCONNSYMFALLBACK++; return frozen_connect(w, a, b, L, budget, path); }
  RevTab* RT = rev_table(w); int nw = (int)w.size(); W wi = inverse(w);
  W ww[2]; for (int e = 0; e < 2; e++) { const W& we = e ? wi : w; ww[e].resize(2 * nw); for (int y = 0; y < 2 * nw; y++) ww[e][y] = we[y % nw]; }
  unordered_map<K128, K128, KH128> par[2]; vector<W> fr[2];
  K128 ka = pack_w(ca), kb = pack_w(cb);
  par[0][ka] = 0; par[1][kb] = 0; fr[0] = {ca}; fr[1] = {cb};   // 0 marks a root (no real key is 0)
  int depth[2] = {0, 0}; vector<pair<K128, W>> nb;
  while (!fr[0].empty() && !fr[1].empty()) {
    int sd = fr[0].size() <= fr[1].size() ? 0 : 1;
    vector<W> nx;
    for (auto& s : fr[sd]) {
      K128 ks = pack_w(s);
      sym_neighbours(w, ww, RT, s, L, nb);
      for (auto& kw : nb) {
        K128 k = kw.first;
        if (par[sd].count(k)) continue;
        par[sd][k] = ks;
        if (par[1 - sd].count(k)) {
          if (path) {
            vector<W> p0, p1; K128 cur = k;
            while (cur != 0) { p0.push_back(unpack_w(cur)); cur = par[sd][cur]; }
            cur = par[1 - sd][k];
            while (cur != 0) { p1.push_back(unpack_w(cur)); cur = par[1 - sd][cur]; }
            reverse(p0.begin(), p0.end()); for (auto& x : p1) p0.push_back(x);
            if (sd == 1) reverse(p0.begin(), p0.end());
            *path = p0;
          }
          NCONNSYMFOUND++;
          return depth[0] + depth[1] + 1;
        }
        nx.push_back(kw.second);
        if (par[sd].size() > budget) return -1;
      }
    }
    fr[sd].swap(nx); depth[sd]++;
  }
  return -1;
}
static bool SYMCONNECT = false;   // Round 39: --symconnect
static int fconnect(const W& w, const W& a, const W& b, int L, size_t budget, vector<W>* path) { return SYMCONNECT ? frozen_connect_sym(w, a, b, L, budget, path) : frozen_connect(w, a, b, L, budget, path); }
// Round 39: descent of a long start word (--descend).  Greedy: the shortest forward move result while it is shorter; then, if the word
// is still longer than L, a breadth-first search of the undirected ball of cap |current| (at most budget words) for a strictly shorter
// word, and repeat.  Returns the final word (canonical); every step is an edge of the undirected frozen graph.
static bool DESCEND = false; static size_t DESCBUDGET = 200000;
static size_t NDESC = 0, NDESCSHORTER = 0, NDESCLE = 0, NDESCPLATEAU = 0, NDESCSKIP = 0;
static size_t NDESCLONG = 0;   // Round 40: greedy steps on start words longer than 60 letters
static size_t NDESC120 = 0, NDESC120LE = 0, NDESC120LE60 = 0, MAXDESC120 = 0, MAXLONG = 0;   // Round 40: start words longer than 120 (beyond the old --mcap default)
static W descend_word(const W& w, const W& s0, int L) {
  W s = canon_cyc(s0);
  if ((int)w.size() > 60) return s;
  while ((int)s.size() > 60) {   // greedy forward descent for long words (generic reduction, no packing)
    // Round 40: same result as the Round 39 loop (the shortest forward-move result, ties broken by the least canonical word), but the
    // reduced length of every move is computed from the two junction cancellations first (pass 1), and only the moves of minimal length
    // are built and canonicalised (pass 2); moves that swallow a whole word are reduced in full (as before).  Needed for start words of
    // hundreds of letters (spawn cap raised with --mcap).
    W wi = inverse(w); W best; int ns = (int)s.size(), nw = (int)w.size(), mm = min(ns, nw);
    W ss2(2 * ns); for (int x = 0; x < 2 * ns; x++) ss2[x] = s[x % ns];
    W wd[2]; for (int e = 0; e < 2; e++) { const W& we = e ? wi : w; wd[e].resize(2 * nw); for (int y = 0; y < 2 * nw; y++) wd[e][y] = we[y % nw]; }
    auto movelen = [&](int e, int i, int j, W* out) -> int {   // reduced length of rot_i(s) rot_j(w^e) (0: empty); builds it if out
      const u8* B0 = wd[e].data();
      int k1 = 0; while (k1 < mm && ss2[i + ns - 1 - k1] == INV(B0[j + k1])) k1++;
      bool general = k1 >= mm; int k2 = 0;
      if (!general) { int m2 = min(ns - k1, nw - k1); while (k2 < m2 && ss2[i + k2] == INV(B0[j + nw - 1 - k2])) k2++; if (k2 >= m2) general = true; }
      if (!general && !out) return ns + nw - 2 * (k1 + k2);
      W t; for (int k = 0; k < ns; k++) t.push_back(ss2[i + k]); for (int k = 0; k < nw; k++) t.push_back(B0[j + k]);
      cyc_reduce(t); if (out) *out = t; return (int)t.size(); };
    int bl = ns;
    for (int e = 0; e < 2; e++) for (int i = 0; i < ns; i++) for (int j = 0; j < nw; j++) { int l = movelen(e, i, j, nullptr); if (l > 0 && l < bl) bl = l; }
    if (bl >= ns) return s;
    for (int e = 0; e < 2; e++) for (int i = 0; i < ns; i++) for (int j = 0; j < nw; j++) {
      if (movelen(e, i, j, nullptr) != bl) continue;
      W t; movelen(e, i, j, &t); if (t.empty() || (int)t.size() != bl) continue; W ct = canon_cyc(t);
      if (best.empty() || ct < best) best = ct; }
    if (best.empty() || best.size() >= s.size()) return s;
    s = best; NDESCLONG++;
  }
  RevTab* RT = rev_table(w); int nw = (int)w.size(); W wi = inverse(w);
  W ww[2]; for (int e = 0; e < 2; e++) { const W& we = e ? wi : w; ww[e].resize(2 * nw); for (int y = 0; y < 2 * nw; y++) ww[e][y] = we[y % nw]; }
  vector<pair<K128, W>> nb;
  for (;;) {
    bool moved = true;
    while (moved && (int)s.size() > L) {   // greedy
      moved = false; sym_neighbours(w, ww, RT, s, (int)s.size() - 1, nb);
      W best; for (auto& kw : nb) if (best.empty() || kw.second.size() < best.size() || (kw.second.size() == best.size() && kw.second < best)) best = kw.second;
      if (!best.empty() && best.size() < s.size()) { s = best; moved = true; }
    }
    if ((int)s.size() <= L) return s;
    // plateau search: undirected ball of cap |s|, first strictly shorter word
    unordered_set<K128, KH128> seen; vector<W> q = {s}; seen.insert(pack_w(s)); W found;
    for (size_t qi = 0; qi < q.size() && found.empty() && seen.size() < DESCBUDGET; qi++) {
      sym_neighbours(w, ww, RT, q[qi], (int)s.size(), nb);
      for (auto& kw : nb) { if (kw.second.size() < s.size()) { found = kw.second; break; } if (seen.insert(kw.first).second) q.push_back(kw.second); }
    }
    if (found.empty()) return s;
    NDESCPLATEAU++; s = found;
  }
}
// ---------------------------------------------------------------- Round 40 (track exact): sharpened P3 excess and a packed ball
// Pieces of W: common prefixes of two distinct elements of R (the distinct rotations of W and W^-1).  For an element r of R the longest
// piece starting at r's first letter is the longest common prefix of r with another element of R, i.e. with a neighbour of r in sorted
// order.  P_k = the longest product of k pieces that is a subword of an element of R; pieces are closed under subwords, so the greedy
// product (longest piece at each step) starting at each element of R is optimal (research/round-39-undirected.md §4.2), and P_k is the
// maximum of the greedy k-step reach over all elements of R (capped at |W|).  P3 <=> 2 P_3 < |W|.  Theorem 3 (research/round-40-exact.md
// §1): for W not a proper power with P3 (in particular C'(1/6)), every partner s' ~ s^{+-1} in G_W lies in the undirected ball of s of cap
// max(|s|, |s'|) + Estar(W),
//   Estar = max(2m, P_2, 2P_4 - |W|, 2P_4 + 2P_3 - 2|W|, 2P_4 + 2m - |W|, 2P_4 + 2P_3 + 2m - 2|W|, 2P_4 + 2P_2 + 2m - 2|W|)
// (= max(2m, 2P_4 + 2m - |W|) under P3), which is <= E(W) = max(2m, 10m - |W|, 16m - 2|W|) of Theorem 2 and <= 4m - 1.
struct PieceInfo { int n = 0, m = 0, P2 = 0, P3 = 0, P4 = 0; bool pp = false, c16 = false, p3 = false; int Eold = 0, Estar = 0; };
static PieceInfo piece_info(const W& w) {
  PieceInfo I; int n = (int)w.size(); I.n = n;
  for (int d = 1; d < n && !I.pp; d++) if (n % d == 0) { bool pw = true; for (int i = 0; i < n && pw; i++) if (w[i] != w[(i + d) % n]) pw = false; if (pw) I.pp = true; }
  vector<W> R; W wi = inverse(w); for (int e = 0; e < 2; e++) { const W& v = e ? wi : w; for (int i = 0; i < n; i++) R.push_back(rotate_to(v, i)); }
  sort(R.begin(), R.end()); R.erase(unique(R.begin(), R.end()), R.end());
  int nr = (int)R.size(); vector<int> lp(nr, 0);
  auto lcp = [&](const W& a, const W& b) { int k = 0; while (k < n && a[k] == b[k]) k++; return k; };
  for (int i = 0; i + 1 < nr; i++) { int k = lcp(R[i], R[i + 1]); lp[i] = max(lp[i], k); lp[i + 1] = max(lp[i + 1], k); }
  map<W, int> idx; for (int i = 0; i < nr; i++) idx[R[i]] = i;
  int best[5] = {0, 0, 0, 0, 0};
  for (int i = 0; i < nr; i++) {
    int pos = 0, cur = i;
    for (int k = 1; k <= 4; k++) {
      int l = lp[cur]; if (l == 0) { best[k] = max(best[k], pos); continue; }
      pos = min(n, pos + l); best[k] = max(best[k], pos);
      if (pos >= n) { for (int k2 = k + 1; k2 <= 4; k2++) best[k2] = n; break; }
      cur = idx[rotate_to(R[i], pos)];
    }
  }
  I.m = best[1]; I.P2 = best[2]; I.P3 = best[3]; I.P4 = best[4];
  I.c16 = 6 * I.m < n; I.p3 = 2 * I.P3 < n;
  I.Eold = max(2 * I.m, max(10 * I.m - n, 16 * I.m - 2 * n));
  int m = I.m, P2 = I.P2, P3 = I.P3, P4 = I.P4;
  I.Estar = max({2 * m, P2, 2 * P4 - n, 2 * P4 + 2 * P3 - 2 * n, 2 * P4 + 2 * m - n, 2 * P4 + 2 * P3 + 2 * m - 2 * n, 2 * P4 + 2 * P2 + 2 * m - 2 * n});
  return I;
}
struct KSet {   // open-addressing set of K128 keys (0 = empty slot; a real key has a non-zero length field), load <= 1/2
  vector<K128> t; size_t n = 0, mask = 0;
  void init(int lg) { t.assign((size_t)1 << lg, 0); mask = t.size() - 1; n = 0; }
  void grow() { vector<K128> o; o.swap(t); t.assign(o.size() * 2, 0); mask = t.size() - 1; n = 0;
    for (K128 k : o) if (k != 0) { size_t h = KH128()(k) & mask; while (t[h] != 0) h = (h + 1) & mask; t[h] = k; n++; } }
  bool insert(K128 k) { if ((n + 1) * 2 > t.size()) grow(); size_t h = KH128()(k) & mask;
    while (t[h] != 0) { if (t[h] == k) return false; h = (h + 1) & mask; } t[h] = k; n++; return true; }
};
static int cyc_reduce_arr(const u8* in, int n, u8* out) {   // free and cyclic reduction of in[0..n) into out; returns the length
  int m = 0; for (int i = 0; i < n; i++) { if (m > 0 && out[m - 1] == INV(in[i])) m--; else out[m++] = in[i]; }
  int a = 0, b = m; while (b - a >= 2 && out[a] == INV(out[b - 1])) { a++; b--; }
  if (a > 0) memmove(out, out + a, b - a); return b - a;
}
// Packed undirected ball of cap C: the component of s in the graph of frozen_family_sym (forward moves F(z), B-moves B(z), (D') moves),
// restricted to cyclic words of length <= C.  Keys are canonical packed words (canon_pack_raw, as in frozen_family_sym); the BFS queue holds
// keys only (no per-word allocation); B-move conjugators q are enumerated by an explicit DFS.  Optionally collects the keys of the words
// of length <= L0.  Returns the number of words; *full = the budget was reached (the ball may be incomplete).
// Round 40: canonical packed key without modulo arithmetic (doubled arrays); the same key as canon_pack_raw (least rotation of t or of
// t^-1 in the letter order, t's rotation on a tie), checked against frozen_family_sym by --ballcheck.
static inline int least_rot_dbl(const u8* s, int n) {   // s = doubled word (2n letters)
  int i = 0, j = 1, k = 0;
  while (i < n && j < n && k < n) { u8 a = s[i + k], b = s[j + k]; if (a == b) { k++; continue; } if (a > b) i += k + 1; else j += k + 1; if (i == j) j++; k = 0; }
  return min(i, j);
}
static inline K128 canon_fast(const u8* t, int n) {
  u8 a[128], b[128];
  for (int k = 0; k < n; k++) { a[k] = a[k + n] = t[k]; b[k] = b[k + n] = INV(t[n - 1 - k]); }
  int r1 = n > 1 ? least_rot_dbl(a, n) : 0, r2 = n > 1 ? least_rot_dbl(b, n) : 0;
  const u8* src = memcmp(a + r1, b + r2, n) <= 0 ? a + r1 : b + r2;
  u64 lo = 0, hi = 0; int n1 = n < 32 ? n : 32;
  for (int k = n1 - 1; k >= 0; k--) lo = (lo << 2) | src[k];
  for (int k = n - 1; k >= 32; k--) hi = (hi << 2) | src[k];
  return ((K128)hi << 64) | (K128)lo | ((K128)n << 120);
}
static size_t BP_WORDS = 0, BP_ADD = 0, BP_FMOVE = 0, BP_BWORDS = 0, BP_FULLNEED = 0, BP_FULLSEG = 0; static bool WINDOWED = true, CANONFAST = true;   // Round 40: --nowindow examines every forward move (validation)
static size_t ball_packed(const W& w, const W& s0, int cap, size_t budget, int L0, vector<K128>* low, bool* full) {
  W ca = canon_cyc(s0); int nw = (int)w.size(), n0 = (int)ca.size();
  if (cap > 60 || n0 > 60 || nw > 60) { fprintf(stderr, "ball_packed: words longer than 60\n"); exit(3); }
  RevTab* RT = rev_table(w); W wi = inverse(w);
  u8 ww[2][128]; for (int e = 0; e < 2; e++) { const W& we = e ? wi : w; for (int y = 0; y < 2 * nw; y++) ww[e][y] = we[y % nw]; }
  // Round 40: window index of V_e = (W^e)^-1 (cyclic), for every window length 1..nw: sorted (code, start position)
  u8 vv[2][64]; vector<pair<u64, int>> widx[2][64];
  for (int e = 0; e < 2; e++) { const W& we = e ? wi : w; for (int y = 0; y < nw; y++) vv[e][y] = INV(we[nw - 1 - y]);
    for (int need = 1; need <= nw && need < 32; need++) { for (int qq = 0; qq < nw; qq++) { u64 c = 0; for (int x = 0; x < need; x++) c = (c << 2) | vv[e][(qq + x) % nw]; widx[e][need].push_back({c, qq}); }
      sort(widx[e][need].begin(), widx[e][need].end()); } }
  KSet S; S.init(12); vector<K128> Q; Q.reserve(4096);
  u8 rot[64], t[256], red[256], ss[128], q[64];
  bool stop = false;
  auto add = [&](const u8* x, int n) { BP_ADD++; K128 key = CANONFAST ? canon_fast(x, n) : canon_pack_raw(x, n, rot); if (!S.insert(key)) return; Q.push_back(key);
    if (low && n <= L0) low->push_back(key); if (Q.size() >= budget) stop = true; };
  { K128 k0 = pack_w(ca); S.insert(k0); Q.push_back(k0); if (low && n0 <= L0) low->push_back(k0); }
  for (size_t qi = 0; qi < Q.size() && !stop; qi++) {
    K128 key = Q[qi]; int ns = (int)(key >> 120);
    for (int i = 0; i < ns; i++) ss[i] = (u8)((key >> (2 * i)) & 3);
    for (int x = ns; x < 2 * ns; x++) ss[x] = ss[x - ns];
    int m = min(ns, nw);
    auto fmove = [&](int e, int i, int j) {   // the forward move rot_i(s) rot_j(W^e), exactly as in frozen_family_sym
      const u8* B0 = ww[e]; BP_FMOVE++;
      int k1 = 0; while (k1 < m && ss[i + ns - 1 - k1] == INV(B0[j + k1])) k1++;
      bool general = k1 >= m; int k2 = 0;
      if (!general) { int m2 = min(ns - k1, nw - k1); while (k2 < m2 && ss[i + k2] == INV(B0[j + nw - 1 - k2])) k2++; if (k2 >= m2) general = true; }
      if (!general) {
        int len = ns + nw - 2 * (k1 + k2); if (len > cap) return;
        int p = 0; for (int x = k2; x < ns - k1; x++) t[p++] = ss[i + x]; for (int y = k1; y < nw - k2; y++) t[p++] = B0[j + y];
        add(t, len);
      } else {
        int p = 0; for (int x = 0; x < ns; x++) t[p++] = ss[i + x]; for (int y = 0; y < nw; y++) t[p++] = B0[j + y];
        int len = cyc_reduce_arr(t, p, red); if (len == 0 || len > cap) return; add(red, len);
      }
    };
    // A move (i, j, e) has length ns + nw - 2(k1 + k2) when it is not general, so it is within the cap only if k1 + k2 >= need; general moves
    // have k1 + k2 >= min(ns, nw).  With C = rot_j(W^e)^-1 = rot_{-j}(V_e), V_e = (W^e)^-1, k1 + k2 is the length of the maximal common
    // segment of the cyclic words s and V_e around the cut (s[i + t] = V_e[-j + t] for -k1 <= t < k2).  So only alignments with a common
    // segment of length >= need are examined: windows of length need of s are looked up in an index of the windows of V_e; a segment is
    // taken from its first window (left-maximal), and every cut inside it (including the cuts of general moves, whose segment has length
    // >= min(ns, nw)) is a candidate (i, j) passed to fmove, which computes the move exactly as frozen_family_sym; if need <= 0 (short
    // words) or a segment would wrap around s (length >= |s|, also when the alignment matches all the way round and has no first window,
    // caught at p = 0), every (i, j, e) is examined.
    int need = (ns + nw - cap + 1) / 2; if (need > m) need = m;
    bool fullloop = need <= 0 || need >= 32 || !WINDOWED;
    if (!fullloop) {
      static thread_local vector<pair<int, int>> cand; cand.clear();
      u64 msk = need >= 32 ? ~0ULL : ((1ULL << (2 * need)) - 1);
      for (int e = 0; e < 2 && !fullloop; e++) { const vector<pair<u64, int>>& IX = widx[e][need]; const u8* V = vv[e];
        u64 code = 0; for (int x = 0; x < need; x++) code = (code << 2) | ss[x];
        for (int p = 0; p < ns && !fullloop; p++) {
          if (p > 0) code = ((code << 2) | ss[p + need - 1]) & msk;
          auto lo = lower_bound(IX.begin(), IX.end(), make_pair(code, -1));
          for (; lo != IX.end() && lo->first == code; ++lo) { int qq = lo->second;
            if (ss[(p - 1 + ns) % ns] == V[(qq - 1 + nw) % nw]) {   // not the first window of its segment (left-maximal start only) ...
              if (p == 0) { int a = 0; while (a + need < ns && ss[(ns - 1 - a) % ns] == V[(qq - 1 - a + 2 * nw) % nw]) a++; if (a + need >= ns) { fullloop = true; break; } }
              continue; }   // ... unless the alignment matches all the way round s (no first window; caught at p = 0): examine every move
            int b = 0; while (need + b < ns && ss[(p + need + b) % ns] == V[(qq + need + b) % nw]) b++;
            int ell = need + b;
            if (ell >= ns) { fullloop = true; break; }   // the segment would wrap around s: examine every move (degenerate, rare)
            for (int c = 0; c <= ell; c++) { int i = (p + c) % ns, jp = (qq + c) % nw; int j = (nw - jp) % nw; cand.push_back({e * 64 + i, j}); }
          } } }
      if (!fullloop) for (auto& cj : cand) { if (stop) break; fmove(cj.first / 64, cj.first % 64, cj.second); }
    }
    if (fullloop) { if (need <= 0) BP_FULLNEED++; else BP_FULLSEG++; for (int e = 0; e < 2 && !stop; e++) for (int i = 0; i < ns && !stop; i++) for (int j = 0; j < nw && !stop; j++) fmove(e, i, j); }
    int Qmax = (cap - ns - nw) / 2;   // B-moves q Z q^-1 v, 1 <= |q| <= Qmax (DFS over freely reduced q)
    if (Qmax >= 1 && !stop) {
      int lq = 0; int nxt[64];   // nxt[d] = next letter to try at depth d
      nxt[0] = 0;
      while (lq >= 0 && !stop) {
        if (nxt[lq] >= 4 || lq >= Qmax) { lq--; if (lq >= 0) nxt[lq]++; continue; }
        u8 l = (u8)nxt[lq]; if (lq > 0 && l == INV(q[lq - 1])) { nxt[lq]++; continue; }
        q[lq] = l; int L = lq + 1;
        for (int i = 0; i < ns && !stop; i++) { u8 z0 = ss[i], zl = ss[i + ns - 1];
          if (q[L - 1] == INV(z0) || q[L - 1] == zl) continue;
          for (int e = 0; e < 2 && !stop; e++) { const u8* B0 = ww[e];
            for (int j = 0; j < nw && !stop; j++) {
              if (q[0] == B0[j] || B0[j + nw - 1] == INV(q[0])) continue;
              int p = 0; for (int a = 0; a < L; a++) t[p++] = q[a]; for (int x = 0; x < ns; x++) t[p++] = ss[i + x];
              for (int a = L - 1; a >= 0; a--) t[p++] = INV(q[a]); for (int y = 0; y < nw; y++) t[p++] = B0[j + y];
              BP_BWORDS++; add(t, p);
            } } }
        lq++; nxt[lq] = 0;
      }
    }
    if (!stop) { auto it = RT->m.find(key); if (it != RT->m.end()) for (auto& X : it->second) if ((int)X.size() <= cap && !stop) add(X.data(), (int)X.size()); }   // (D') moves
  }
  if (full) *full = stop; BP_WORDS += Q.size(); return Q.size();
}
static bool P3EXACT = false; static size_t P3BUDGET = 2000000;   // Round 40: --p3exact (Theorem 3 caps in the closure), --p3budget N
static map<int, PieceInfo> P3INFO; static size_t NP3COMP = 0, NP3LONG = 0, NP3SKIP = 0, NP3FULL = 0, NP3C16 = 0, NP3WORDS = 0;
static bool SYMBFS = false;    // Round 38: --symbfs uses frozen_family_sym (undirected) for non-torus families in the closure
// Round 38: exact flat hash map for the closure's visited-state tables.  A key is the compact binary string of keyof (class id, word
// length, 2 bits per letter); keys of at most 16 bytes (words of length <= 40) are packed into one K128 (zero padded; injective because
// the length is part of the key), longer keys go to a std::unordered_map.  Linear probing, load <= 0.7.  Key 0 marks an empty slot
// (impossible for a real key: the length field of a non-empty word is non-zero).
template <class V> struct CMap {
  vector<K128> keys; vector<V> vals; size_t n = 0, mask = 0; unordered_map<string, V> big;
  CMap() { keys.assign(1 << 16, 0); vals.assign(1 << 16, V()); mask = (1 << 16) - 1; }
  static bool pk(const string& k, K128& out) { if (k.size() > 16) return false; out = 0; for (size_t i = 0; i < k.size(); i++) out |= (K128)(unsigned char)k[i] << (8 * i); return true; }
  size_t slot(K128 k) const { size_t h = KH128()(k) & mask; while (keys[h] != 0 && keys[h] != k) h = (h + 1) & mask; return h; }
  void grow() { vector<K128> ok; vector<V> ov; ok.swap(keys); ov.swap(vals); size_t cap = ok.size() * 2; keys.assign(cap, 0); vals.assign(cap, V()); mask = cap - 1;
    for (size_t i = 0; i < ok.size(); i++) if (ok[i] != 0) { size_t h = slot(ok[i]); keys[h] = ok[i]; vals[h] = ov[i]; } }
  V* get(const string& k) { K128 q; if (!pk(k, q)) { auto it = big.find(k); return it == big.end() ? nullptr : &it->second; } size_t h = slot(q); return keys[h] != 0 ? &vals[h] : nullptr; }
  void set(const string& k, const V& v) { K128 q; if (!pk(k, q)) { if (!big.count(k)) n++; big[k] = v; return; }
    if ((n + 1) * 10 > keys.size() * 7) grow(); size_t h = slot(q); if (keys[h] == 0) { keys[h] = q; n++; } vals[h] = v; }
  size_t size() const { return n; }
};
static vector<string> DCNAME; static unordered_map<string, int> DCID;   // interned D-coset strings
static int dcid(const string& s) { auto it = DCID.find(s); if (it != DCID.end()) return it->second; int id = (int)DCNAME.size(); DCNAME.push_back(s); DCID[s] = id; return id; }
// Round 38: longest piece m of the symmetrised closure of w (common prefix of two distinct rotations of w^{+-1}); returns m if
// 6m < |w| (C'(1/6)) and w is not a proper power, else 0.
static int c16_piece(const W& w) {
  int n = (int)w.size(); for (int d = 1; d < n; d++) if (n % d == 0) { bool pw = true; for (int i = 0; i < n && pw; i++) if (w[i] != w[(i + d) % n]) pw = false; if (pw) return 0; }
  vector<W> R; W wi = inverse(w); for (int e = 0; e < 2; e++) { const W& v = e ? wi : w; for (int i = 0; i < n; i++) R.push_back(rotate_to(v, i)); }
  sort(R.begin(), R.end()); R.erase(unique(R.begin(), R.end()), R.end());
  int m = 0; for (size_t i = 0; i + 1 < R.size(); i++) { int k = 0; while (k < n && R[i][k] == R[i + 1][k]) k++; m = max(m, k); }
  return 6 * m < n ? m : 0;
}
static bool C16EXACT = false; static map<int, int> C16M; static size_t NC16COMP = 0;
static size_t NC16LONG = 0, NC16SKIP = 0;   // Round 39: C'(1/6) components with a start word longer than L (cap |s| + E); cap > 60 (not exact)
static bool E1PRIME = false;   // Round 39: E(W) = max(2m, 10m - |W|, 16m - 2|W|) (Theorem 1') instead of 4m - 1
static bool SLOWBFS = false;   // Round 38: --slowbfs uses the Round 37 frozen_family in the closure
static int BFSCAP = 0;         // Round 38: --bfscap C (0 or <= L: off)
static size_t NBIGSTATES = 0, NBIGFULL = 0, NBIGEXTRA = 0;   // Round 38: states of the cap-C balls, budget hits, words <= L beyond the cap-L ball (not counted exactly)
static vector<W> ffam(const W& w, const W& a, int L, size_t budget) { return SYMBFS ? frozen_family_sym(w, a, L, budget) : SLOWBFS ? frozen_family(w, a, L, budget) : frozen_family_fast(w, a, L, budget); }
static map<tuple<int, int, int, int, int>, vector<TBlock>> TBLOCKS;   // (P, Q, t, r, maxlen) -> blocks sorted by length
static size_t NTEXACT = 0, NTEXACTSEQ = 0, NTEXACTSHORT = 0;
// Exact family slice: every cyclic word s' (canon_cyc) with |s'| <= L and s' ~ s^{+-1} in G = <x,y | x^P y^Q> (Lemma E),
// plus the start word itself (as in frozen_family).  Returns false if the normal form of s is shorter than 2 (not used).
static bool torus_exact_family(int P, int Q, const W& s0, int L, vector<K128>& out) {
  out.clear();
  W s = s0; cyc_reduce(s);
  vector<GSyl> N = gbar_cnf(s, P, Q);
  if (N.size() < 2 || L > 56) return false;
  if (N[0].t != 0) rotate(N.begin(), N.begin() + 1, N.end());
  int n2 = (int)N.size(); int chit = chi_of(s, P, Q);
  auto cst = [&](int t, int r) { int m = t == 0 ? P : Q; r = ((r % m) + m) % m; return min(r, m - r); };
  vector<int> mn(n2); int summn = 0; for (int i = 0; i < n2; i++) { mn[i] = cst(N[i].t, N[i].r); summn += mn[i]; }
  out.push_back(pack_w(canon_cyc(s)));
  NTEXACT++;
  if (summn > L) { NTEXACTSHORT++; return true; }
  vector<const vector<TBlock>*> BL(n2);
  for (int i = 0; i < n2; i++) {
    int ml = L - (summn - mn[i]);
    auto key = make_tuple(P, Q, N[i].t, N[i].r, ml);
    auto it = TBLOCKS.find(key);
    if (it == TBLOCKS.end()) {
      vector<TBlock> b; gen_blocks(N[i].t, N[i].r, ml, P, Q, b);
      stable_sort(b.begin(), b.end(), [](const TBlock& u, const TBlock& v) { return u.w.size() < v.w.size(); });
      it = TBLOCKS.emplace(key, std::move(b)).first;
    }
    BL[i] = &it->second;
  }
  int CH = max(P, Q) * L, NC = 2 * CH + 1;
  // reach[i][l][c]: the blocks i..n2-1 can have total length exactly l and total chi exactly c - CH
  vector<vector<char>> ex((size_t)(n2 + 1) * (L + 1), vector<char>()), le;
  auto at = [&](vector<vector<char>>& T, int i, int l) -> vector<char>& { return T[(size_t)i * (L + 1) + l]; };
  for (auto& v : ex) v.assign(NC, 0);
  at(ex, n2, 0)[CH] = 1;
  for (int i = n2 - 1; i >= 0; i--) {
    set<pair<int, int>> pr; for (auto& b : *BL[i]) pr.insert({(int)b.w.size(), b.chi});
    for (auto& p : pr) for (int l = p.first; l <= L; l++) { const vector<char>& src = at(ex, i + 1, l - p.first); vector<char>& dst = at(ex, i, l);
      for (int c = 0; c < NC; c++) if (src[c]) { int c2 = c + p.second; if (c2 >= 0 && c2 < NC) dst[c2] = 1; } }
  }
  le = ex;
  for (int i = 0; i <= n2; i++) for (int l = 1; l <= L; l++) { vector<char>& d = at(le, i, l); const vector<char>& p = at(le, i, l - 1); for (int c = 0; c < NC; c++) d[c] |= p[c]; }
  W buf; buf.reserve(L + 1);
  function<void(int, int, int)> dfs = [&](int i, int len, int chi) {
    if (i == n2) { if (chi == chit) { NTEXACTSEQ++; out.push_back(pack_w(canon_cyc(buf))); if (out.size() >= ((size_t)1 << 24) && (out.size() & (out.size() - 1)) == 0) { sort(out.begin(), out.end()); out.erase(unique(out.begin(), out.end()), out.end()); } } return; }
    for (auto& b : *BL[i]) {
      int l2 = len + (int)b.w.size(); if (l2 > L) break;
      int c2 = chit - chi - b.chi + CH; if (c2 < 0 || c2 >= NC) continue;
      if (!at(le, i + 1, L - l2)[c2]) continue;
      size_t m0 = buf.size(); buf.insert(buf.end(), b.w.begin(), b.w.end());
      dfs(i + 1, l2, chi + b.chi);
      buf.resize(m0);
    }
  };
  dfs(0, 0, 0);
  sort(out.begin(), out.end()); out.erase(unique(out.begin(), out.end()), out.end());
  // the start word first (as in frozen_family)
  K128 k0 = pack_w(canon_cyc(s)); auto it0 = find(out.begin(), out.end(), k0); if (it0 != out.end()) iter_swap(out.begin(), it0);
  return true;
}

// ------------------------------------------------------------------ main
// ---------------------------------------------------------------- Round 43: checkpoint writer / reader (binary, native layout)
struct CkW {
  FILE* f = nullptr; size_t bytes = 0;
  explicit CkW(const string& fn) { f = fopen(fn.c_str(), "wb"); if (!f) { perror("checkpoint: open for writing"); exit(4); } setvbuf(f, nullptr, _IOFBF, 1 << 24); }
  void raw(const void* p, size_t n) { if (n && fwrite(p, 1, n, f) != n) { perror("checkpoint: write"); exit(4); } bytes += n; }
  void u(u64 x) { raw(&x, 8); }
  void i(i64 x) { raw(&x, 8); }
  void str(const string& x) { u(x.size()); raw(x.data(), x.size()); }
  void w(const W& x) { u(x.size()); raw(x.data(), x.size()); }
  void vi(const vector<int>& x) { u(x.size()); raw(x.data(), sizeof(int) * x.size()); }
  void m2(const M2& m) { i(m.a); i(m.b); i(m.c); i(m.d); }
  void tag(const char* t) { str(string(t)); }
  void done() { tag("END-OF-CHECKPOINT"); if (fclose(f) != 0) { perror("checkpoint: close"); exit(4); } f = nullptr; }
};
struct CkR {
  FILE* f = nullptr; size_t bytes = 0;
  explicit CkR(const string& fn) { f = fopen(fn.c_str(), "rb"); if (!f) { perror("checkpoint: open for reading"); exit(4); } setvbuf(f, nullptr, _IOFBF, 1 << 24); }
  void raw(void* p, size_t n) { if (n && fread(p, 1, n, f) != n) { fprintf(stderr, "checkpoint: truncated file\n"); exit(4); } bytes += n; }
  u64 u() { u64 x; raw(&x, 8); return x; }
  i64 i() { i64 x; raw(&x, 8); return x; }
  string str() { u64 n = u(); if (n > (1ull << 32)) { fprintf(stderr, "checkpoint: bad string length\n"); exit(4); } string x(n, '\0'); raw(&x[0], n); return x; }
  W w() { u64 n = u(); if (n > (1ull << 32)) { fprintf(stderr, "checkpoint: bad word length\n"); exit(4); } W x(n); raw(x.data(), n); return x; }
  vector<int> vi() { u64 n = u(); if (n > (1ull << 32)) { fprintf(stderr, "checkpoint: bad vector length\n"); exit(4); } vector<int> x(n); raw(x.data(), sizeof(int) * n); return x; }
  M2 m2() { M2 m; m.a = i(); m.b = i(); m.c = i(); m.d = i(); return m; }
  void tag(const char* t) { string x = str(); if (x != t) { fprintf(stderr, "checkpoint: expected section %s, found %s\n", t, x.c_str()); exit(4); } }
  void done() { tag("END-OF-CHECKPOINT"); char c; if (fread(&c, 1, 1, f) == 1) { fprintf(stderr, "checkpoint: trailing data\n"); exit(4); } fclose(f); f = nullptr; }
};
// an open-addressing table, slot by slot (the restored table has the same capacity and the same slot of every key)
template <class V, class FW> static void ck_put_cmap(CkW& o, const CMap<V>& m, FW wv) {
  o.u(m.keys.size()); o.u(m.n); o.u(m.mask); size_t occ = 0; for (K128 k : m.keys) if (k != 0) occ++; o.u(occ);
  for (size_t i = 0; i < m.keys.size(); i++) if (m.keys[i] != 0) { o.u(i); o.raw(&m.keys[i], sizeof(K128)); wv(m.vals[i]); }
  o.u(m.big.size()); for (auto& kv : m.big) { o.str(kv.first); wv(kv.second); }
}
template <class V, class FR> static void ck_get_cmap(CkR& r, CMap<V>& m, FR rv) {
  size_t cap = r.u(); m.n = r.u(); m.mask = r.u(); if (cap == 0 || (cap & (cap - 1)) || m.mask != cap - 1) { fprintf(stderr, "checkpoint: bad table\n"); exit(4); }
  m.keys.assign(cap, 0); m.vals.assign(cap, V()); size_t occ = r.u();
  for (size_t j = 0; j < occ; j++) { size_t i = r.u(); if (i >= cap) { fprintf(stderr, "checkpoint: bad slot\n"); exit(4); } K128 k; r.raw(&k, sizeof(K128)); m.keys[i] = k; m.vals[i] = rv(); }
  m.big.clear(); size_t nb = r.u(); for (size_t j = 0; j < nb; j++) { string k = r.str(); m.big[k] = rv(); }
  if (occ + nb != m.n) { fprintf(stderr, "checkpoint: table count mismatch\n"); exit(4); }
}
struct Node { int cls; W s; M2 F; int parent; int depth; W via; int kind; vector<int> dseq, tseq; };   // Round 35: dseq/tseq = normaliser and Stab sequences used at creation (--chains)   // kind 0 seed / non-torus switch, 1 torus re-entry, 2 hub-partner re-entry, 3 --node
int main(int argc, char** argv) {
  init_sps();
  string refs; int WLMAX = 16, BWL = -1, L = 24, DEPTH = 3; size_t BUDGET = 5000, MAXNODES = 200000; bool pairs = false; int SHOW = 50;
  int DUMPN = 0, DUMPK = 1; size_t ndumpseen = 0, ndump = 0;
  size_t BUDGET2 = 0;   // Round 37 diagnostic: --budget2 N = BFS budget for nodes of depth >= 2 (0: off). With N = 1 and --depth 2 the
                        // children of the start states are recorded in the signature (class, double coset) without being explored.
  bool HUB = false, REENTER = false; int HSLACK = 4, TWL = 40, HUBSHOW = 200, REDEPTH = 1000; size_t HBUDGET = 100000;
  vector<string> files, nodespecs, connect; string DUMPCLS;
  string SIGFILE; int FAMTEST_L = 0; size_t FAMTEST_B = 200000; int FAMTEST_MAX = 5000; int FAMTEST_SHOW = 40; int CHAINS = 0; string CHAING;   // Round 35
  bool EXACTT = false; vector<string> torusfam, torusbrute;   // Round 36
  string INFSTABFILE;   // Round 37: write classes with infinite/large Stab(W) (skipped by the family test) for round37_exact_infstab.py
  string CKFILE, RESUMEFILE; size_t CKNODE = 0; double CKTIME = 0; bool CKEND = false; map<string, int> CAPCLSW, CAPINL;   // Round 43
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return argv[++i]; };
    if (a == "--ref") refs = nx();
    else if (a == "--wl") WLMAX = stoi(nx());
    else if (a == "--bwl") BWL = stoi(nx());
    else if (a == "--L") L = stoi(nx());
    else if (a == "--budget") BUDGET = stoull(nx());
    else if (a == "--budget2") BUDGET2 = stoull(nx());
    else if (a == "--depth") DEPTH = stoi(nx());
    else if (a == "--maxnodes") MAXNODES = stoull(nx());
    else if (a == "--show") SHOW = stoi(nx());
    else if (a == "--dumpends") DUMPN = stoi(nx());      // print every DUMPK-th T(2,P) end state with R in D (independent re-check)
    else if (a == "--dumpevery") DUMPK = stoi(nx());
    else if (a == "--pairs") pairs = true;
    else if (a == "--mcap") MCAP = stoi(nx());
    else if (a == "--hub") HUB = true;
    else if (a == "--hslack") HSLACK = stoi(nx());
    else if (a == "--hbudget") HBUDGET = stoull(nx());
    else if (a == "--hubshow") HUBSHOW = stoi(nx());
    else if (a == "--reenter") REENTER = true;
    else if (a == "--redepth") REDEPTH = stoi(nx());     // re-enter torus families only from nodes of depth < REDEPTH
    else if (a == "--twl") TWL = stoi(nx());             // re-enter T(2,P) families only for P + 2 <= TWL
    else if (a == "--node") nodespecs.push_back(nx());
    else if (a == "--notorusgiven") NOTORUSGIVEN = true;
    else if (a == "--nodes") { ifstream in(nx()); string ln; while (getline(in, ln)) if (!ln.empty() && ln[0] != '#') nodespecs.push_back(ln); }   // file of "W,s,a,b,c,d" lines
    else if (a == "--connect") { for (int k = 0; k < 5; k++) connect.push_back(nx()); }
    else if (a == "--dumpclasses") DUMPCLS = nx();      // write every frozen class met (word, WL, first depth, nodes)
    else if (a == "--sig") SIGFILE = nx();              // Round 35: closure signature (components, nodes, end states)
    else if (a == "--famtest") { FAMTEST_L = stoi(nx()); FAMTEST_B = stoull(nx()); }   // Round 35: cross-component family test
    else if (a == "--famtestmax") FAMTEST_MAX = stoi(nx());
    else if (a == "--famshow") FAMTEST_SHOW = stoi(nx());
    else if (a == "--chaing") CHAING = nx();            // Round 35: restrict --chains to coincidences with g = this matrix (a,b,c,d, sign-normalised) or its inverse
    else if (a == "--chains") CHAINS = stoi(nx());      // Round 35: full chain data of the first K coincidences (certificates)
    else if (a == "--exacttorus") EXACTT = true;        // Round 36: exact torus families (Lemma E + Lemma K) instead of the BFS
    else if (a == "--infstab") INFSTABFILE = nx();
    else if (a == "--bfscap") BFSCAP = stoi(nx());     // Round 38: non-torus BFS balls at cap C, words <= L processed
    else if (a == "--slowbfs") SLOWBFS = true;          // Round 38: Round 37 BFS (validation)
    else if (a == "--symbfs") SYMBFS = true;            // Round 38: undirected frozen-family BFS (forward moves and their inverses)
    else if (a == "--c16exact") C16EXACT = true;        // Round 38: C'(1/6) classes at the exact cap L + 4m - 1 (use with --symbfs)
    else if (a == "--symconnect") SYMCONNECT = true;    // Round 39: undirected bidirectional frozen_connect in the family test and hub search
    else if (a == "--descend") DESCEND = true;          // Round 39: descend start words longer than L before the frozen search
    else if (a == "--descbudget") DESCBUDGET = stoull(nx());
    else if (a == "--e1prime") E1PRIME = true;
    else if (a == "--p3exact") P3EXACT = true;          // Round 40: P3 (and C'(1/6)) classes at the Theorem 3 cap max(L, |s'|) + Estar(W), packed ball
    else if (a == "--p3budget") P3BUDGET = stoull(nx());
    else if (a == "--ckptfile") CKFILE = nx();          // Round 43: checkpoint file to write
    else if (a == "--ckptnode") CKNODE = stoull(nx());  // Round 43: write the checkpoint before processing node N
    else if (a == "--ckpttime") CKTIME = stod(nx());    // Round 43: ... or at the first node index divisible by 500 after S seconds
    else if (a == "--ckptend") CKEND = true;            // Round 43: ... or (also) when the BFS queue is exhausted
    else if (a == "--resume") RESUMEFILE = nx();        // Round 43: continue the BFS from a checkpoint
    else if (a == "--capcls") { ifstream in(nx()); string W0; int c; while (in >> W0 >> c) CAPCLSW[W0] = c; }   // Round 43: extra-cap pass
    else if (a == "--capclsinline") { ifstream in(nx()); string W0; int c; while (in >> W0 >> c) CAPINL[W0] = c; }   // Round 43 (validation of --capcls):
      // the listed classes use the cap during the BFS (as --bfscap, per class) instead of in a pass after it
    else if (a == "--nowindow") WINDOWED = false;
    else if (a == "--slowcanon") CANONFAST = false;
    else if (a == "--pieceinfo") {   // Round 40: lines "W ...": n m P2 P3 P4 pp c16 p3 Eold Estar (cross-check with round40_exact_p3caps.py)
      ifstream fin(nx()); string line, W0; while (getline(fin, line)) { istringstream ls(line); if (!(ls >> W0) || W0[0] == '#') continue;
        W w = s2w(W0); cyc_reduce(w); PieceInfo I = piece_info(w);
        printf("PIECE %s n %d m %d P2 %d P3 %d P4 %d pp %d c16 %d p3 %d Eold %d Estar %d\n", W0.c_str(), I.n, I.m, I.P2, I.P3, I.P4, (int)I.pp, (int)I.c16, (int)I.p3, I.Eold, I.Estar); }
      return 0;
    }
    else if (a == "--ballcheck") {   // Round 40 validation: lines "W s C": ball_packed and frozen_family_sym must give the same word set
      ifstream fin(nx()); string line, W0, S0; size_t tot = 0, bad = 0, nw_ = 0; double t1 = 0, t2 = 0;
      while (getline(fin, line)) { istringstream ls(line); int C; if (!(ls >> W0 >> S0 >> C)) continue;
        W w = s2w(W0), x1 = s2w(S0); cyc_reduce(w); cyc_reduce(x1);
        auto a0 = chrono::steady_clock::now(); vector<W> f = frozen_family_sym(w, x1, C, 100000000); auto a1 = chrono::steady_clock::now();
        vector<K128> low; bool fu = false; size_t nb = ball_packed(w, x1, C, 100000000, 60, &low, &fu); auto a2 = chrono::steady_clock::now();
        t1 += chrono::duration<double>(a1 - a0).count(); t2 += chrono::duration<double>(a2 - a1).count();
        set<K128> A, B; for (auto& q : f) A.insert(pack_w(canon_cyc(q))); for (K128 k : low) B.insert(k);
        tot++; nw_ += nb; bool ok = A == B && nb == f.size(); if (!ok) bad++;
        printf("BALLCHECK W %s s %s cap %d: sym %zu packed %zu %s\n", W0.c_str(), S0.c_str(), C, f.size(), nb, ok ? "same" : "MISMATCH"); fflush(stdout); }
      printf("# ballcheck: %zu lines, %zu words, mismatches %zu, time frozen_family_sym %.2fs, ball_packed %.2fs\n", tot, nw_, bad, t1, t2); return 0;
    }
    else if (a == "--thm3check") {   // Round 40: lines "W s EXTRA [budget]" (P3 classes): falsification test of Theorem 3.  B = packed ball of s
      // of cap c0 + EXTRA, c0 = |s| + Estar; every t in B is a partner of s, so Theorem 3 says t lies in the ball of cap max(|s|,|t|) + Estar.
      // Checked for every t in B with max(|s|,|t|) + Estar < c0 + EXTRA (balls of caps |s| .. c0 + EXTRA - 1).  VIOLATION = a counterexample.
      // Also reported: the largest observed excess c_min(t) - max(|s|,|t|), c_min(t) = least cap whose ball contains t (is 2m enough?).
      ifstream fin(nx()); string line, W0, S0; size_t tot = 0, viol = 0, tested = 0, bud = 0, nover2m = 0; int gmaxex = -1000;
      while (getline(fin, line)) { istringstream ls(line); int EX; size_t bc = 3000000; if (!(ls >> W0 >> S0 >> EX)) continue; ls >> bc;
        W w = s2w(W0), x1 = s2w(S0); cyc_reduce(w); cyc_reduce(x1); PieceInfo I = piece_info(w);
        bool anyc = getenv("THM3_ANY") != nullptr;   // Round 40 (Q4 heuristic): also non-P3 classes, with Estar := 0, so that a "violation"
        // is just a word t whose least cap exceeds max(|s|,|t|) (observed excess > 0); no theorem is tested for such classes
        if (I.pp || (!I.p3 && !anyc)) { printf("THM3CHECK W %s s %s: not P3 / proper power, skipped\n", W0.c_str(), S0.c_str()); continue; }
        if (!I.p3) I.Estar = 0;
        int ns = (int)x1.size(), c0 = ns + I.Estar, cb = c0 + EX; if (cb > 60) { printf("THM3CHECK W %s s %s: cap %d > 60, skipped\n", W0.c_str(), S0.c_str(), cb); continue; }
        vector<K128> big; bool fb = false; size_t nb = ball_packed(w, x1, cb, bc, 60, &big, &fb);
        size_t lt = 0, lv = 0; bool lbud = fb; int maxex = -1;   // maxex: largest observed excess c_min(t) - max(|s|,|t|) over the tested t
        vector<vector<K128>> balls(cb + 1);
        for (int c = ns; c < cb && !fb; c++) { bool fs = false; ball_packed(w, x1, c, bc, 60, &balls[c], &fs); if (fs) { lbud = true; break; } sort(balls[c].begin(), balls[c].end()); }
        if (!lbud) for (K128 k : big) { int lk = (int)(k >> 120); int base = max(ns, lk), need = base + I.Estar; if (need >= cb) continue; lt++;
          int cm = -1; for (int c = base; c < cb; c++) if (binary_search(balls[c].begin(), balls[c].end(), k)) { cm = c; break; }
          if (cm < 0) cm = cb;   // t lies in the cap-cb ball only
          if (cm > need) { lv++; if (lv <= 3) printf("THM3VIOLATION W %s s %s t %s cap %d (least cap %d)\n", W0.c_str(), S0.c_str(), w2s(unpack_w(k)).c_str(), need, cm); }
          maxex = max(maxex, cm - base); }
        tot++; tested += lt; viol += lv; if (lbud) bud++; if (maxex > 2 * I.m) nover2m++; gmaxex = max(gmaxex, maxex - 2 * I.m);
        printf("THM3CHECK W %s s %s m %d P4 %d Estar %d caps %d..%d: ball %zu, words tested %zu, violations %zu, largest observed excess %d (2m = %d)%s\n", W0.c_str(), S0.c_str(), I.m, I.P4, I.Estar, c0, cb, nb, lt, lv, maxex, 2 * I.m, lbud ? " BUDGET" : "");
        fflush(stdout); }
      printf("# thm3check: %zu lines, words tested %zu, violations %zu, budget %zu; lines whose largest observed excess exceeds 2m: %zu (max of excess - 2m: %d)\n", tot, tested, viol, bud, nover2m, gmaxex); return 0;
    }
    else if (a == "--p3scan") {   // Round 40: lines "W s L0 CAP BUDGET [tag]": partners of length <= L0 in the packed undirected balls of caps L0
      // (the closure's family) and CAP (the Theorem 3 cap); SAME = equal partner sets and the cap-CAP ball complete (exact family)
      ifstream fin(nx()); string line, W0, S0; size_t tot = 0, same = 0, diff = 0, bud = 0, words = 0; auto ts = chrono::steady_clock::now();
      double tlimit = getenv("P3SCAN_TLIMIT") ? atof(getenv("P3SCAN_TLIMIT")) : 1e18;
      while (getline(fin, line)) { istringstream ls(line); int L0, CP; size_t bc = 2000000; string tag = "-"; if (!(ls >> W0 >> S0 >> L0 >> CP)) continue; ls >> bc >> tag;
        if (chrono::duration<double>(chrono::steady_clock::now() - ts).count() > tlimit) { printf("# p3scan: time limit reached\n"); break; }
        W w = s2w(W0), x1 = s2w(S0); cyc_reduce(w); cyc_reduce(x1);
        vector<K128> l0, l1; bool f0 = false, f1 = false; auto a0 = chrono::steady_clock::now();
        size_t n0 = ball_packed(w, x1, L0, bc, L0, &l0, &f0), n1 = ball_packed(w, x1, CP, bc, L0, &l1, &f1);
        double dt = chrono::duration<double>(chrono::steady_clock::now() - a0).count();
        sort(l0.begin(), l0.end()); sort(l1.begin(), l1.end());
        size_t only1 = 0; { size_t i = 0; for (K128 k : l1) { while (i < l0.size() && l0[i] < k) i++; if (i >= l0.size() || l0[i] != k) only1++; } }
        bool bh = f0 || f1; tot++; words += n0 + n1;
        const char* st = bh ? "BUDGET" : (only1 || l0.size() != l1.size()) ? "DIFFERENT" : "SAME";
        if (bh) bud++; else if (only1 || l0.size() != l1.size()) diff++; else same++;
        printf("P3SCAN W %s s %s L0 %d cap %d tag %s: partners<=L0 %zu (cap L0) %zu (cap %d), only at cap %zu; balls %zu %zu; %.2fs %s\n", W0.c_str(), S0.c_str(), L0, CP, tag.c_str(), l0.size(), l1.size(), CP, only1, n0, n1, dt, st);
        fflush(stdout); }
      printf("# p3scan: %zu lines, SAME %zu, DIFFERENT %zu, BUDGET %zu, ball words %zu, %.1fs (add calls %zu, forward-move pairs examined %zu, B-move words built %zu; words with every move examined: short %zu, long segment %zu)\n", tot, same, diff, bud, words, chrono::duration<double>(chrono::steady_clock::now() - ts).count(), BP_ADD, BP_FMOVE, BP_BWORDS, BP_FULLNEED, BP_FULLSEG); return 0;
    }          // Round 39: --c16exact with E(W) of Theorem 1' instead of 4m - 1
    else if (a == "--symballs") {   // Round 38: FILE with lines "W s L0 CSYM CDIR [budget]": partners of length <= L0 in the directed balls of caps L0 and
      // CDIR and in the undirected ball of cap CSYM; counts of the differences (coverage of the undirected search)
      ifstream fin(nx()); string line, W0, S0; size_t tot = 0, nd1 = 0, nd2 = 0, nbud = 0;
      while (getline(fin, line)) { istringstream ls(line); int L0, CS, CD; size_t bc = 3000000; if (!(ls >> W0 >> S0 >> L0 >> CS >> CD)) continue; ls >> bc;
        W w = s2w(W0), x1 = s2w(S0); cyc_reduce(w); cyc_reduce(x1);
        vector<W> d0 = frozen_family_fast(w, x1, L0, bc), d1 = frozen_family_fast(w, x1, CD, bc), sy = frozen_family_sym(w, x1, CS, bc);
        bool bh = d0.size() >= bc || d1.size() >= bc || sy.size() >= bc; if (bh) nbud++;
        unordered_set<K128, KH128> A0, A1, AS; for (auto& q : d0) if ((int)q.size() <= L0) A0.insert(pack_w(q)); for (auto& q : d1) if ((int)q.size() <= L0) A1.insert(pack_w(q)); for (auto& q : sy) if ((int)q.size() <= L0) AS.insert(pack_w(q));
        size_t a1notS = 0, SnotA1 = 0; for (auto& k : A1) if (!AS.count(k)) a1notS++; for (auto& k : AS) if (!A1.count(k)) SnotA1++;
        tot++; if (a1notS) nd1++; if (SnotA1) nd2++;
        printf("SYMBALLS W %s s %s L0 %d: directed cap %d: %zu, directed cap %d: %zu, undirected cap %d: %zu; in dir-%d not in undir: %zu, in undir not in dir-%d: %zu; balls %zu %zu %zu%s\n",
               W0.c_str(), S0.c_str(), L0, L0, A0.size(), CD, A1.size(), CS, AS.size(), CD, a1notS, CD, SnotA1, d0.size(), d1.size(), sy.size(), bh ? " BUDGET" : ""); fflush(stdout); }
      printf("# symballs: %zu lines, lines with directed-cap words missing from the undirected ball %zu, lines with undirected words missing from the directed ball %zu, budget %zu\n", tot, nd1, nd2, nbud); return 0;
    }
    else if (a == "--symcheck") {   // Round 38 validation: "W,s,C": the undirected ball S of cap C is closed under forward moves, and every
      // cyclically reduced X of length <= C with a forward move into S lies in S (brute force over all cyclic words of length <= C)
      vector<string> parts; stringstream ss(nx()); string item; while (getline(ss, item, ',')) parts.push_back(item);
      W w = s2w(parts[0]), x1 = s2w(parts[1]); cyc_reduce(w); cyc_reduce(x1); int C = stoi(parts[2]);
      vector<W> S = frozen_family_sym(w, x1, C, 100000000); vector<W> Fd = frozen_family_fast(w, x1, C, 100000000);
      unordered_set<K128, KH128> SS; for (auto& q : S) SS.insert(pack_w(q));
      size_t bad1 = 0, bad2 = 0, nx_ = 0, nhit = 0;
      for (auto& z : S) { vector<W> one = {z}; // forward moves of z
        W wi = inverse(w); for (int e = 0; e < 2; e++) { const W& we = e ? wi : w; for (size_t i = 0; i < z.size(); i++) for (size_t j = 0; j < w.size(); j++) {
          W t; for (size_t k = 0; k < z.size(); k++) t.push_back(z[(i + k) % z.size()]); for (size_t k = 0; k < w.size(); k++) t.push_back(we[(j + k) % w.size()]);
          cyc_reduce(t); if (t.empty() || (int)t.size() > C) continue; if (!SS.count(pack_w(canon_cyc(t)))) bad1++; } } }
      // brute force: all canonical cyclically reduced words of length 1..C
      W cur; W wi = inverse(w);
      function<void(int)> rec = [&](int n) {
        if ((int)cur.size() == n) { if (n >= 2 && cur.front() == INV(cur.back())) return; if (canon_cyc(cur) != cur) return; nx_++;
          bool into = false;
          for (int e = 0; e < 2 && !into; e++) { const W& we = e ? wi : w; for (size_t i = 0; i < cur.size() && !into; i++) for (size_t j = 0; j < w.size() && !into; j++) {
            W t; for (size_t k = 0; k < cur.size(); k++) t.push_back(cur[(i + k) % cur.size()]); for (size_t k = 0; k < w.size(); k++) t.push_back(we[(j + k) % w.size()]);
            cyc_reduce(t); if (t.empty() || (int)t.size() > C) continue; if (SS.count(pack_w(canon_cyc(t)))) into = true; } }
          if (into) { nhit++; if (!SS.count(pack_w(cur))) { bad2++; if (bad2 <= 5) printf("SYMCHECK missing %s\n", w2s(cur).c_str()); } }
          return; }
        for (u8 l = 0; l < 4; l++) { if (!cur.empty() && l == INV(cur.back())) continue; cur.push_back(l); rec(n); cur.pop_back(); } };
      for (int n = 1; n <= C; n++) rec(n);
      printf("SYMCHECK W %s s %s cap %d: undirected ball %zu (directed ball %zu; reached by B-moves %zu, C-moves %zu); forward moves leaving the ball %zu; cyclic words <= cap %zu, with a forward move into the ball %zu, not in the ball %zu\n",
             w2s(w).c_str(), w2s(x1).c_str(), C, S.size(), Fd.size(), NSYM_B, NSYM_C, bad1, nx_, nhit, bad2);
      return 0;
    }
    else if (a == "--conncheck") {   // Round 39 validation: lines "W s C K": S = undirected ball of s at cap C; for K words t of S
      // frozen_connect_sym(s, t, C) must connect, with a path whose consecutive words are joined by a forward move in one of the two
      // directions (brute-force edge test); for K random cyclically reduced words t of length <= C not in S it must not connect.
      ifstream fin(nx()); string line, W0, S0; size_t npos = 0, nposok = 0, nneg = 0, nnegok = 0, nbadpath = 0, nsteps = 0; mt19937_64 rng(3939);
      auto fwd = [&](const W& w, const W& z, const W& target) -> bool { W wi = inverse(w); W ct = canon_cyc(target);
        for (int e = 0; e < 2; e++) { const W& we = e ? wi : w; for (size_t i = 0; i < z.size(); i++) for (size_t j = 0; j < w.size(); j++) {
          W t; for (size_t k = 0; k < z.size(); k++) t.push_back(z[(i + k) % z.size()]); for (size_t k = 0; k < w.size(); k++) t.push_back(we[(j + k) % w.size()]);
          cyc_reduce(t); if (!t.empty() && canon_cyc(t) == ct) return true; } } return false; };
      while (getline(fin, line)) { istringstream ls(line); int C, K; if (!(ls >> W0 >> S0 >> C >> K)) continue;
        W w = s2w(W0), x1 = s2w(S0); cyc_reduce(w); cyc_reduce(x1);
        vector<W> S = frozen_family_sym(w, x1, C, 100000000); unordered_set<K128, KH128> SS; for (auto& q : S) SS.insert(pack_w(q));
        for (int k = 0; k < K && !S.empty(); k++) { const W& t = S[(size_t)k * S.size() / K]; vector<W> path; npos++;
          int d = frozen_connect_sym(w, x1, t, C, 100000000, &path);
          if (d >= 0) { nposok++; bool ok = !path.empty() && canon_cyc(path.front()) == canon_cyc(x1) && canon_cyc(path.back()) == canon_cyc(t);
            for (size_t q = 0; q + 1 < path.size() && ok; q++) { nsteps++; if ((int)path[q + 1].size() > C || !(fwd(w, path[q], path[q + 1]) || fwd(w, path[q + 1], path[q]))) ok = false; }
            if (!ok) { nbadpath++; printf("CONNCHECK BADPATH W %s s %s t %s\n", W0.c_str(), S0.c_str(), w2s(t).c_str()); } }
          else printf("CONNCHECK MISS W %s s %s t %s\n", W0.c_str(), S0.c_str(), w2s(t).c_str()); }
        for (int k = 0; k < K; k++) { W t; int n = 2 + (int)(rng() % (C - 1)); for (int r = 0; r < 1000 && (int)t.size() < n; r++) { u8 l = rng() % 4; if (!t.empty() && l == INV(t.back())) continue; t.push_back(l); }
          cyc_reduce(t); if (t.empty() || SS.count(pack_w(canon_cyc(t)))) continue; nneg++;
          int d = frozen_connect_sym(w, x1, t, C, 100000000, nullptr); if (d < 0) nnegok++; else printf("CONNCHECK FALSEPOS W %s s %s t %s\n", W0.c_str(), S0.c_str(), w2s(t).c_str()); }
        printf("CONNCHECK W %s s %s cap %d: ball %zu\n", W0.c_str(), S0.c_str(), C, S.size()); fflush(stdout); }
      printf("# conncheck: positives %zu connected %zu (paths checked %zu steps, bad paths %zu); negatives %zu not connected %zu\n", npos, nposok, nsteps, nbadpath, nneg, nnegok); return 0;
    }
    else if (a == "--bfscheck") {   // Round 38: lines "W s cap [budget]": frozen_family and frozen_family_fast must agree (words and order)
      ifstream fin(nx()); string line, W0, S0; size_t tot = 0, bad = 0, nst = 0; double t_old = 0, t_new = 0;
      while (getline(fin, line)) { istringstream ls(line); int cp; size_t bc = 3000000; if (!(ls >> W0 >> S0 >> cp)) continue; ls >> bc;
        W w = s2w(W0), x1 = s2w(S0); cyc_reduce(w); cyc_reduce(x1);
        auto t0 = chrono::steady_clock::now(); vector<W> f0 = frozen_family(w, x1, cp, bc); auto t1 = chrono::steady_clock::now();
        vector<W> f1 = frozen_family_fast(w, x1, cp, bc); auto t2 = chrono::steady_clock::now();
        t_old += chrono::duration<double>(t1 - t0).count(); t_new += chrono::duration<double>(t2 - t1).count();
        tot++; nst += f0.size(); if (f0 != f1) { bad++; printf("BFSCHECK MISMATCH W %s s %s cap %d: %zu vs %zu\n", W0.c_str(), S0.c_str(), cp, f0.size(), f1.size()); } }
      printf("# bfscheck: %zu lines, %zu states, mismatches %zu, time old %.2fs new %.2fs, fast-path fallbacks %zu\n", tot, nst, bad, t_old, t_new, BFSFAST_FALLBACK); return 0;
    }
    else if (a == "--capdiff") {   // Round 38 diagnostic: "W,s,L0,C1,C2[,npaths]": words of length <= L0 in the cap-C2 ball but not in the cap-C1 ball, with explicit frozen paths (cap C2)
      vector<string> parts; stringstream ss(nx()); string item; while (getline(ss, item, ',')) parts.push_back(item);
      W w = s2w(parts[0]), x1 = s2w(parts[1]); cyc_reduce(w); cyc_reduce(x1); int L0 = stoi(parts[2]), C1 = stoi(parts[3]), C2 = stoi(parts[4]); int np = parts.size() > 5 ? stoi(parts[5]) : 3;
      vector<W> f1 = frozen_family_fast(w, x1, C1, 30000000), f2 = frozen_family_fast(w, x1, C2, 30000000);
      unordered_set<string> in1; for (auto& q : f1) in1.insert(w2s(q));
      vector<W> d; for (auto& q : f2) if ((int)q.size() <= L0 && !in1.count(w2s(q))) d.push_back(q);
      map<int,int> bylen; for (auto& q : d) bylen[(int)q.size()]++;
      printf("CAPDIFF W %s s %s L0 %d caps %d/%d: balls %zu %zu, words <= L0 only in the cap-%d ball: %zu; by length:", w2s(w).c_str(), w2s(x1).c_str(), L0, C1, C2, f1.size(), f2.size(), C2, d.size());
      for (auto& kv : bylen) printf(" %d:%d", kv.first, kv.second); printf("\n");
      for (int k = 0; k < (int)d.size() && k < np; k++) { vector<W> path; int dd = frozen_connect(w, x1, d[k], C2, 30000000, &path);
        printf("PATH %s: distance %d; lengths", w2s(d[k]).c_str(), dd); for (auto& q : path) printf(" %zu", q.size()); printf("\n  words"); for (auto& q : path) printf(" %s", w2s(q).c_str()); printf("\n"); }
      return 0;
    }
    else if (a == "--famballs2") {   // Round 38: --famballs with the fast BFS
      ifstream fin(nx()); string W0, S0; int L0, CP; size_t tot = 0, diff = 0, bud = 0; string line;
      while (getline(fin, line)) {
        istringstream ls(line); size_t bc = 300000; if (!(ls >> W0 >> S0 >> L0 >> CP)) continue; ls >> bc;
        W w = s2w(W0), x1 = s2w(S0); cyc_reduce(w); cyc_reduce(x1);
        vector<W> f0 = ffam(w, x1, L0, bc), f1 = ffam(w, x1, CP, bc);   // --symbfs given before --famballs2: undirected balls
        size_t n0 = 0, n1 = 0; for (auto& q : f0) if ((int)q.size() <= L0) n0++; for (auto& q : f1) if ((int)q.size() <= L0) n1++;
        bool bh = f0.size() >= bc || f1.size() >= bc; tot++; if (n0 != n1) diff++; if (bh) bud++;
        printf(SYMBFS ? "FAMBALLS(undirected) W %s s %s L0 %d cap %d: partners<=L0 %zu (cap L0) %zu (cap %d); balls %zu %zu%s%s\n" : "FAMBALLS W %s s %s L0 %d cap %d: partners<=L0 %zu (cap L0) %zu (cap %d); balls %zu %zu%s%s\n", w2s(w).c_str(), w2s(x1).c_str(), L0, CP, n0, n1, CP,
               f0.size(), f1.size(), bh ? " BUDGET" : "", n0 != n1 ? " DIFFERENT" : "");
        fflush(stdout);
      }
      printf("# famballs2: %zu lines, partner sets different %zu, budget hit %zu\n", tot, diff, bud); return 0;
    }      // Round 37: INFSTAB blocks of the classes the family test cannot enumerate
    else if (a == "--fconnect") {   // Round 36 diagnostic: "W,a,b,L[,budget]": explicit frozen path from (W,a) to (W,b) (bidirectional BFS, |s| <= L)
      vector<string> parts; stringstream ss(nx()); string item; while (getline(ss, item, ',')) parts.push_back(item);
      W w = s2w(parts[0]), x1 = s2w(parts[1]), x2 = s2w(parts[2]); cyc_reduce(w); cyc_reduce(x1); cyc_reduce(x2);
      int Lc = stoi(parts[3]); size_t bc = parts.size() > 4 ? stoull(parts[4]) : 20000000; vector<W> path;
      int d = frozen_connect(w, x1, x2, Lc, bc, &path);
      printf("FCONNECT W %s a %s b %s cap %d budget %zu: %s", w2s(w).c_str(), w2s(x1).c_str(), w2s(x2).c_str(), Lc, bc, d >= 0 ? "CONNECTED" : "not found");
      if (d >= 0) { printf(", path length %d:", d); for (auto& q : path) printf(" %s", w2s(q).c_str()); }
      printf("\n"); fflush(stdout); return 0;
    }
    else if (a == "--famball") {   // Round 37 diagnostic: "W,s,L0,Lmax[,budget]": frozen BFS balls of Fam(W,[s]) at caps L0..Lmax; partners of length <= L0 in each
      vector<string> parts; stringstream ss(nx()); string item; while (getline(ss, item, ',')) parts.push_back(item);
      W w = s2w(parts[0]), x1 = s2w(parts[1]); cyc_reduce(w); cyc_reduce(x1); int L0 = stoi(parts[2]), Lm = stoi(parts[3]);
      size_t bc = parts.size() > 4 ? stoull(parts[4]) : 3000000;
      printf("FAMBALL W %s s %s L0 %d:", w2s(w).c_str(), w2s(x1).c_str(), L0);
      for (int c = L0; c <= Lm; c++) { vector<W> fam = frozen_family(w, x1, c, bc); size_t n0 = 0; for (auto& q : fam) if ((int)q.size() <= L0) n0++;
        printf(" cap %d: %zu (ball %zu%s)", c, n0, fam.size(), fam.size() >= bc ? " BUDGET" : ""); fflush(stdout); if (fam.size() >= bc) break; }
      printf("\n"); return 0;
    }
    else if (a == "--famballs") {   // Round 37 batch form of --famball: FILE with lines "W s L0 CAP [budget]"; prints per line the number of
      // partners of length <= L0 in the frozen BFS balls with caps L0 and CAP, and the two ball sizes (validation of exact cap bounds, §2)
      ifstream fin(nx()); string W0, S0; int L0, CP; size_t tot = 0, diff = 0, bud = 0; string line;
      while (getline(fin, line)) {
        istringstream ls(line); size_t bc = 300000; if (!(ls >> W0 >> S0 >> L0 >> CP)) continue; ls >> bc;
        W w = s2w(W0), x1 = s2w(S0); cyc_reduce(w); cyc_reduce(x1);
        vector<W> f0 = frozen_family(w, x1, L0, bc), f1 = frozen_family(w, x1, CP, bc);
        size_t n0 = 0, n1 = 0; for (auto& q : f0) if ((int)q.size() <= L0) n0++; for (auto& q : f1) if ((int)q.size() <= L0) n1++;
        bool bh = f0.size() >= bc || f1.size() >= bc; tot++; if (n0 != n1) diff++; if (bh) bud++;
        printf("FAMBALLS W %s s %s L0 %d cap %d: partners<=L0 %zu (cap L0) %zu (cap %d); balls %zu %zu%s%s\n", w2s(w).c_str(), w2s(x1).c_str(), L0, CP, n0, n1, CP,
               f0.size(), f1.size(), bh ? " BUDGET" : "", n0 != n1 ? " DIFFERENT" : "");
      }
      printf("# famballs: %zu lines, partner sets different %zu, budget hit %zu\n", tot, diff, bud); return 0;
    }
    else if (a == "--famnew") {   // Round 37 diagnostic: "W,s,L0,CAP,BWL,CLSFILE": partners of length <= L0 in the cap-CAP ball that the cap-L0
      // ball misses; for each its Whitehead-minimal length (WL) and whether its class (wcanon) is among the class words of CLSFILE
      // (first field of each line, e.g. the class words of a closure's --dumpclasses file or a list made from its signature)
      vector<string> parts; stringstream ss(nx()); string item; while (getline(ss, item, ',')) parts.push_back(item);
      W w = s2w(parts[0]), x1 = s2w(parts[1]); cyc_reduce(w); cyc_reduce(x1); int L0 = stoi(parts[2]), CP = stoi(parts[3]), BW = stoi(parts[4]);
      unordered_set<string> known; { ifstream fin(parts[5]); string line; while (getline(fin, line)) { istringstream ls(line); string c; if (ls >> c) known.insert(c); } }
      vector<W> f0 = frozen_family(w, x1, L0, 3000000), f1 = frozen_family(w, x1, CP, 3000000);
      unordered_set<string> in0; for (auto& q : f0) in0.insert(w2s(q));
      size_t nnew = 0, nb = 0, nunk = 0, ntor = 0; map<string, int> unk;
      for (auto& q : f1) { if ((int)q.size() > L0 || in0.count(w2s(q))) continue; nnew++;
        if (is_torus(q)) { ntor++; continue; }   // torus partners (any WL) are end states of the closure
        WCanon C = wcanon(q, false, 200000); int wl = (int)C.w.size(); if (wl > BW) continue; nb++;
        if (!known.count(w2s(C.w))) { nunk++; unk[w2s(C.w)]++; } }
      printf("FAMNEW W %s s %s L0 %d cap %d: balls %zu %zu; partners <= L0 missed by the cap-L0 ball %zu (torus words among them %zu), non-torus of WL <= %d %zu, their classes not in %s: %zu words, %zu classes",
             w2s(w).c_str(), w2s(x1).c_str(), L0, CP, f0.size(), f1.size(), nnew, ntor, BW, nb, parts[5].c_str(), nunk, unk.size());
      int sh = 0; for (auto& kv : unk) { if (sh++ < 10) printf(" %s(x%d)", kv.first.c_str(), kv.second); }
      printf("\n"); return 0;
    }
    else if (a == "--torusfam") torusfam.push_back(nx());   // Round 36: "P,Q,s,L[,bfsbudget]": exact slice vs BFS ball (validation)
    else if (a == "--torusbrute") torusbrute.push_back(nx()); // Round 36: "P,Q,s,L": exact slice vs brute force over all cyclic words
    else files.push_back(a);
  }
  if (getenv("SEEDKEYS")) {   // Round 36: torus family keys of the seed states (r torus, frozen r normalised to x^P y^Q)
    map<string, size_t> cnt;
    for (auto& fn : files) { ifstream in(fn); string line; while (getline(in, line)) { if (line.empty() || line[0] == '#') continue;
      stringstream ls(line); string pr; ls >> pr; size_t cm = pr.find(','); W r = s2w(pr.substr(0, cm)), s = s2w(pr.substr(cm + 1)); cyc_reduce(r); cyc_reduce(s);
      TorusInfo T = torus_info(r); if (!T.torus) continue; WCanon C = wcanon(r, false); W m = apply_seq(C.seq, s);
      cnt[fn + " " + torus_famkey(m, T.P, T.Q)]++; } }
    for (auto& kv : cnt) printf("SEEDKEY %s : %zu seed states\n", kv.first.c_str(), kv.second);
    return 0;
  }
  if (!torusfam.empty() || !torusbrute.empty()) {
    for (int mode = 0; mode < 2; mode++) for (auto& spec : (mode == 0 ? torusfam : torusbrute)) {
      vector<string> parts; stringstream ss(spec); string item; while (getline(ss, item, ',')) parts.push_back(item);
      int P = stoi(parts[0]), Q = stoi(parts[1]); W s = s2w(parts[2]); cyc_reduce(s); int Lx = stoi(parts[3]);
      size_t bb = parts.size() > 4 ? stoull(parts[4]) : 20000000;
      auto t0 = chrono::steady_clock::now();
      vector<K128> ex; bool ok = torus_exact_family(P, Q, s, Lx, ex);
      double te = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
      map<int, size_t> bylen; size_t nT2 = 0, nTo = 0; map<int, size_t> wlh;
      for (auto& k : ex) { W w = unpack_w(k); bylen[(int)w.size()]++; }
      printf("TORUSFAM P %d Q %d s %s L %d key %s: exact slice %zu words (ok %d, block sequences %zu) %.2fs; by length:", P, Q, w2s(s).c_str(), Lx, torus_famkey(s, P, Q).c_str(), ex.size(), (int)ok, NTEXACTSEQ, te);
      for (auto& kv : bylen) printf(" %d:%zu", kv.first, kv.second); printf("\n");
      // soundness: every listed word has the family key (independent of the block construction)
      string k0 = torus_famkey(s, P, Q); size_t bad = 0;
      for (auto& k : ex) { W w = unpack_w(k); if (torus_famkey(w, P, Q) != k0 || (int)w.size() > max(Lx, (int)s.size())) bad++; }
      printf("  key check of every listed word: %zu bad\n", bad);
      if (mode == 0) {
        W tw = cat({powx(P), powy(Q)});
        auto t1 = chrono::steady_clock::now();
        vector<W> fam = frozen_family(tw, s, Lx, bb);
        double tb = chrono::duration<double>(chrono::steady_clock::now() - t1).count();
        set<K128> exs(ex.begin(), ex.end()); size_t inex = 0; for (auto& w : fam) if (exs.count(pack_w(w))) inex++;
        printf("  BFS ball (frozen_family, budget %zu): %zu words%s %.2fs; BFS words in the exact slice: %zu / %zu; exact words not in the BFS ball: %zu\n", bb, fam.size(), fam.size() >= bb ? " (BUDGET HIT)" : " (complete)", tb, inex, fam.size(), ex.size() - inex);
        { map<int, size_t> bl; for (auto& w : fam) bl[(int)w.size()]++;   // BFS ball by word length: compare with the exact slice at smaller L
          printf("  BFS ball by length:"); for (auto& kv : bl) printf(" %d:%zu", kv.first, kv.second); printf("\n"); }
        for (auto& k : ex) { W w = unpack_w(k); TorusInfo T = torus_info(w); if (T.torus) { if (T.Q == 2) nT2++; else nTo++; } else wlh[wminlen(w)]++; }
        printf("  exact slice: T(2,.) words %zu, other torus words %zu; non-torus words by WL:", nT2, nTo); for (auto& kv : wlh) printf(" %d:%zu", kv.first, kv.second); printf("\n");
        if (getenv("SAMPLES")) {   // sample lines for the independent checker experiments/round36_torus_keycheck.py:
          // members (every k-th word of the slice) and one-letter mutations of them, labelled by membership in the slice
          size_t ns = stoull(getenv("SAMPLES")), step = max((size_t)1, ex.size() / max((size_t)1, ns)); mt19937_64 rng(12345);
          FILE* fo = fopen(("samples_" + to_string(P) + "_" + to_string(Q) + "_" + to_string(Lx) + ".txt").c_str(), "a");
          for (size_t i = 0; i < ex.size(); i += step) {
            W w = unpack_w(ex[i]); fprintf(fo, "%d %d %s %s 1\n", P, Q, w2s(s).c_str(), w2s(w).c_str());
            W m = w; size_t pos = rng() % m.size(); m[pos] = (u8)((m[pos] + 1 + rng() % 3) % 4); cyc_reduce(m);
            if (m.empty() || (int)m.size() > Lx) continue;
            fprintf(fo, "%d %d %s %s %d\n", P, Q, w2s(s).c_str(), w2s(m).c_str(), exs.count(pack_w(canon_cyc(m))) ? 1 : 0);
          }
          fclose(fo);
        }
        if (getenv("CONNECTN")) {   // explicit frozen paths (AC certificates of membership) for exact words outside the BFS ball
          int nc = stoi(getenv("CONNECTN")), slack = getenv("CONNECTSLACK") ? stoi(getenv("CONNECTSLACK")) : 6, done = 0, okc = 0;
          set<K128> fs; for (auto& w : fam) fs.insert(pack_w(w));
          for (auto& k : ex) { if (done >= nc) break; if (fs.count(k)) continue; W w = unpack_w(k); done++;
            int d = frozen_connect(tw, s, w, Lx + slack, 2000000, nullptr); if (d >= 0) okc++; }
          printf("  explicit frozen paths (cap L+%d, budget 2e6) for %d exact words outside the BFS ball: connected %d\n", slack, done, okc);
        }
      } else {
        // brute force: all cyclically reduced cyclic words of length <= Lx, canon_cyc, with the family key
        set<K128> bf; W w;
        function<void()> rec = [&]() {
          if (!w.empty() && w.front() != INV(w.back())) { W c = canon_cyc(w); if (c == w && torus_famkey(w, P, Q) == k0) bf.insert(pack_w(w)); }
          if ((int)w.size() >= Lx) return;
          for (u8 l = 0; l < 4; l++) { if (!w.empty() && l == INV(w.back())) continue; w.push_back(l); rec(); w.pop_back(); }
        };
        rec();
        set<K128> exs(ex.begin(), ex.end()); size_t miss = 0, extra = 0;
        for (auto& k : bf) if (!exs.count(k)) { miss++; if (miss <= 5) printf("  MISSING %s\n", w2s(unpack_w(k)).c_str()); }
        for (auto& k : exs) if (!bf.count(k) && (int)unpack_w(k).size() <= Lx) { extra++; if (extra <= 5) printf("  EXTRA %s\n", w2s(unpack_w(k)).c_str()); }
        printf("  brute force (all cyclic words <= %d with the key): %zu; missing from the exact slice %zu; extra in the exact slice %zu\n", Lx, bf.size(), miss, extra);
      }
    }
    return 0;
  }
  if (BWL < 0) BWL = WLMAX;
  if (getenv("LEVELCHECK")) {   // print the minimal-level size of x^P y^Q for 2 <= Q <= P <= 41, gcd = 1
    size_t mx = 0;
    for (int P = 2; P <= 41; P++) for (int Q = 2; Q <= P; Q++) { if (__gcd(P, Q) != 1) continue; W w = cat({powx(P), powy(Q)});
      WCanon C = wcanon(w, true); // level BFS inside
      // recount the level
      struct Nd { W w; }; vector<W> V = {C.w}; set<W> seen = {canon_cyc(C.w)};
      for (size_t q = 0; q < V.size(); q++) { int d[4]; wh_deltas(V[q], d); for (int g = 0; g < 7; g++) { if (g < 4 && d[g] != 0) continue; W o = gen_cyc(g, V[q]); if (o.size() != C.w.size()) continue; if (seen.insert(canon_cyc(o)).second) V.push_back(o); } }
      mx = max(mx, V.size()); if (V.size() > 4u * (P + Q)) printf("LEVEL P %d Q %d size %zu\n", P, Q, V.size()); }
    printf("max torus level size %zu\n", mx); return 0;
  }
  if (!connect.empty()) {
    W w = s2w(connect[0]), a = s2w(connect[1]), b = s2w(connect[2]); cyc_reduce(w); cyc_reduce(a); cyc_reduce(b);
    int Lc = stoi(connect[3]); size_t bc = stoull(connect[4]); vector<W> path;
    auto t0 = chrono::steady_clock::now();
    int r = fconnect(w, a, b, Lc, bc, &path);   // Round 39: undirected with --symconnect
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("CONNECT W %s a %s b %s L %d budget %zu -> %s (%d moves) %.1fs\n", w2s(w).c_str(), w2s(a).c_str(), w2s(b).c_str(), Lc, bc, r >= 0 ? "CONNECTED" : "not found", r, el);
    if (r >= 0) for (auto& p : path) printf("  %s\n", w2s(p).c_str());
    return 0;
  }
  if (pairs) {
    string line;
    while (getline(cin, line)) {
      stringstream ls(line); string k, a, b; ls >> k >> a >> b; if (b.empty()) continue;
      W r[2] = {s2w(a), s2w(b)};
      printf("%s", k.c_str());
      for (int i = 0; i < 2; i++) {
        TorusInfo T = torus_info(r[i]);
        if (T.torus) { printf(" | r%d T(%d,%d) len %zu", i, T.Q, T.P, r[i].size()); continue; }
        WCanon C = wcanon(r[i], false);
        W o = apply_seq(C.seq, r[1 - i]);
        TorusInfo To = torus_info(r[1 - i]);
        printf(" | r%d WL %d %s other-in-frame len %zu%s", i, C.minlen, w2s(C.w).c_str(), o.size(), To.torus ? (" (T(" + to_string(To.Q) + "," + to_string(To.P) + "))").c_str() : "");
      }
      printf("\n");
    }
    return 0;
  }
  {
    vector<M2> g; stringstream ss(refs); string item;
    while (getline(ss, item, ';')) { int v[4]; if (sscanf(item.c_str(), "%d,%d,%d,%d", &v[0], &v[1], &v[2], &v[3]) != 4) { fprintf(stderr, "bad ref\n"); return 1; } g.push_back({v[0], v[1], v[2], v[3]}); }
    g.push_back({-1, 0, 0, -1});
    REF = closure(g, 100);
    if (REF.size() > 24) { fprintf(stderr, "reference group not finite\n"); return 1; }
  }
  if (EXACTT) init_tlevels(60);
  printf("# round36_torus_open exacttorus=%d wl<=%d bwl<=%d L=%d budget=%zu depth=%d |ref|=%zu hub=%d hslack=%d hbudget=%zu reenter=%d redepth=%d twl=%d files:", (int)EXACTT, WLMAX, BWL, L, BUDGET, DEPTH, REF.size(), (int)HUB, HSLACK, HBUDGET, (int)REENTER, REDEPTH, TWL);
  for (auto& f : files) printf(" %s", f.c_str()); if (nodespecs.size() <= 4) for (auto& f : nodespecs) printf(" node:%s", f.c_str()); else printf(" (%zu given start states)", nodespecs.size()); printf("\n");
  // visited states: key "cls|word" -> D-coset string of the frame, plus the node that recorded it (-1 = seed)
  // Round 38: memory.  Keys are compact binary strings (class id, length, 2 bits per letter; at most 15 bytes for words of length <= 36,
  // so no heap allocation), and the recorded frame is stored with the D-coset (VISF merged into VIS).  Same information as Round 37.
  struct VRec { int dc = -1; int second = 0; M2 F = I2; };   // dc: interned D-coset string (DCNAME), second: recording node, F: recorded frame
  CMap<VRec> VIS;
  CMap<int> VISRAW;   // (cls, cyclic word) visited by some frozen BFS -> component (node index of that BFS)
  unordered_map<string, string> VISW;  // Round 35 (--chains): key -> raw word recorded (before Stab canonicalisation)
  vector<Node> NODES;
  set<string> nodekeys;
  map<int, array<string, 3>> ROOTORIG;   // Round 35: node index -> given (r, s, F) in the coordinates of the seed / --node line
  size_t nseed = 0, nseedT = 0, nseedbig = 0, nseedrefl = 0, nseedreflbad = 0, nseedcoinc = 0;
  auto keyof = [&](int cls, const W& w) { string r; r.reserve(6 + (w.size() + 3) / 4);
    for (int b = 0; b < 4; b++) r.push_back((char)((cls >> (8 * b)) & 255)); r.push_back((char)(w.size() & 255)); r.push_back((char)((w.size() >> 8) & 255));
    for (size_t i = 0; i < w.size(); i += 4) { unsigned c = 0; for (size_t j = i; j < i + 4 && j < w.size(); j++) c |= (unsigned)w[j] << (2 * (j - i)); r.push_back((char)c); }
    return r; };
  auto add_start = [&](W r, W s, M2 F, int kind) {
    cyc_reduce(r); cyc_reduce(s);
    { TorusInfo T = torus_info(r); if (T.torus && T.Q == 2) { nseedrefl++; if (!in_ref(refl_U(T, F))) { nseedreflbad++; if (nseedreflbad <= 5) printf("# WARNING seed reflection outside D: %s,%s %s -> %s\n", w2s(r).c_str(), w2s(s).c_str(), mstr(F).c_str(), mstr(pnorm(refl_U(T, F))).c_str()); } } }
    if ((kind == 0 || (kind == 3 && NOTORUSGIVEN)) && is_torus(s)) { nseedT++; return; }   // --notorusgiven: also skip given start states with a torus frozen relator
    if (kind == 0 && wminlen(s) > WLMAX) { nseedbig++; return; }   // Round 35: minimal length first (same decision as below)
    WCanon C = wcanon(s, false); if (!C.ok) return;
    if (kind == 0 && C.minlen > WLMAX) { nseedbig++; return; }
    { W chk = apply_seq(C.seq, s); if (canon_cyc(chk) != C.w) { fprintf(stderr, "normalisation check failed\n"); exit(3); } }
    int id = get_class(C.w, C.minlen);
    W t = apply_seq_cap(C.seq, r, 100000); if (t.empty()) { fprintf(stderr, "seed image too long\n"); exit(3); }
    M2 Fh = mul(F, minv(seq_mat(C.seq)));
    vector<int> tq; auto sc = stab_canon(CL[id], t, CHAINS ? &tq : nullptr); W tc = sc.first; M2 Fc = pnorm(mul(Fh, minv(sc.second)));
    string k = keyof(id, tc), dc = mstr(dcoset(Fc));
    VRec* it = VIS.get(k);
    if (it) { if (DCNAME[it->dc] != dc) { nseedcoinc++; printf("SEEDCOINC %s %s %s vs %s\n", w2s(C.w).c_str(), w2s(tc).c_str(), dc.c_str(), DCNAME[it->dc].c_str()); } return; }
    string nk = k + "#" + dc;
    bool push = nodekeys.insert(nk).second;
    VIS.set(k, VRec{dcid(dc), push ? (int)NODES.size() : -1, Fc}); if (CHAINS) VISW[k] = w2s(t);
    if (push) { if (CHAINS) ROOTORIG[(int)NODES.size()] = {w2s(r), w2s(s), mstr(F)}; NODES.push_back({id, tc, Fc, -1, 1, W(), kind, C.seq, tq}); }
  };
  if (RESUMEFILE.empty()) for (auto& fn : files) {   // Round 43: no seed processing when resuming from a checkpoint
    ifstream in(fn); string line;
    while (getline(in, line)) {
      if (line.empty() || line[0] == '#') continue;
      stringstream ls(line); string pr, fr; ls >> pr >> fr;
      size_t cm = pr.find(','); W r = s2w(pr.substr(0, cm)), s = s2w(pr.substr(cm + 1));
      int v[4]; sscanf(fr.c_str(), "%d,%d,%d,%d", &v[0], &v[1], &v[2], &v[3]);
      nseed++; add_start(r, s, M2{v[0], v[1], v[2], v[3]}, 0);
    }
  }
  if (RESUMEFILE.empty()) for (auto& ns : nodespecs) {   // "W,s,a,b,c,d": state (s, W) with W frozen, frame [[a,b],[c,d]]
    vector<string> parts; stringstream ss(ns); string item; while (getline(ss, item, ',')) parts.push_back(item);
    if (parts.size() != 6) { fprintf(stderr, "bad --node\n"); return 1; }
    nseed++; add_start(s2w(parts[1]), s2w(parts[0]), M2{stoll(parts[2]), stoll(parts[3]), stoll(parts[4]), stoll(parts[5])}, 3);
  }
  if (RESUMEFILE.empty()) printf("# seeds %zu: torus partners skipped %zu, partner WL > %d skipped %zu; seed T(2,P) reflections checked %zu (outside D: %zu); seed frame coincidences outside D %zu; start nodes %zu (classes %zu)\n",
         nseed, nseedT, WLMAX, nseedbig, nseedrefl, nseedreflbad, nseedcoinc, NODES.size(), CL.size());
  fflush(stdout);
  // closure
  size_t nskipm = 0, nbfs = 0, nfull = 0, nst = 0, nTend[2] = {0, 0}, nTm = 0, ncoinc = 0, nesc = 0, nshow = 0, nskipcomp = 0;
  size_t nhubsep = 0, nhubbfs = 0, nhubnodes = 0, nhubpart = 0, nhubin = 0, nhubout = 0, nhubesc = 0, nhubopen = 0, nhubshow = 0, nre = 0, nrehub = 0;
  map<int, size_t> nodesbydepth, nodesbykind; map<string, size_t> torusTypes; map<string, size_t> escByH; map<string, size_t> coincByG; vector<M2> GENS_FOUND;
  map<string, size_t> hubClassesMet; map<string, size_t> reTypes;
  map<int, vector<HubP>> HUBC; set<string> hubdone;
  // Round 35 bookkeeping: components (one per frozen BFS), the component of every node, distinct end states
  struct Comp { int node; int cls; string minw; size_t size; bool full; };
  vector<Comp> COMPS; vector<int> NODECOMP;      // NODECOMP[node] = component index
  map<string, string> ENDS;                       // "clsword|torusword" -> "type R-dcoset"
  int nchains = 0;
  auto note_g = [&](const M2& g) { string k = mstr(pnorm(g)); if (coincByG[k]++ == 0 && GENS_FOUND.size() < 64) GENS_FOUND.push_back(g); };
  auto t0 = chrono::steady_clock::now();
  auto chain_str = [&](int n) { string out; vector<int> ch; for (int q = n; q >= 0; q = NODES[q].parent) ch.push_back(q); reverse(ch.begin(), ch.end());
    for (int q : ch) out += string(" [") + (NODES[q].kind == 1 ? "T " : NODES[q].kind == 2 ? "H " : "") + "W " + w2s(CL[NODES[q].cls].w) + " s " + w2s(NODES[q].s) + " F " + mstr(NODES[q].F) + "]"; return out; };
  auto seqstr = [&](const vector<int>& q) { string o; for (int g : q) o += char('0' + g); return o.empty() ? string("-") : o; };
  // Round 35 (--chains): print the full data of a chain from its root to node n (one CNODE line per node)
  auto dump_chain = [&](const char* tag, int n) {
    vector<int> ch; for (int q = n; q >= 0; q = NODES[q].parent) ch.push_back(q); reverse(ch.begin(), ch.end());
    for (int q : ch) {
      const Node& z = NODES[q];
      printf("CNODE %s %d kind %d depth %d W %s s %s F %s via %s dseq %s tseq %s", tag, q, z.kind, z.depth, w2s(CL[z.cls].w).c_str(), w2s(z.s).c_str(), mstr(z.F).c_str(), z.via.empty() ? "-" : w2s(z.via).c_str(), seqstr(z.dseq).c_str(), seqstr(z.tseq).c_str());
      auto it = ROOTORIG.find(q); if (it != ROOTORIG.end()) printf(" root %s %s %s", it->second[0].c_str(), it->second[1].c_str(), it->second[2].c_str());
      printf("\n");
    }
  };
  // a coincidence: state (cls, raw word rawA) seen from node na (frame of the node na), recorded state key k
  // (virtual: the state is the start of a node about to be created from na by switching at via with sequence dseq)
  auto dump_coinc = [&](const char* why, int na, int cls, const W& rawA, const string& k, const W* via, const vector<int>* dseq, const M2& Fa) {
    if (nchains >= CHAINS) return;
    if (!CHAING.empty() && mstr(pnorm(mul(Fa, minv(VIS.get(k)->F)))) != CHAING && mstr(pnorm(mul(VIS.get(k)->F, minv(Fa)))) != CHAING) return;   // --chaing: only this element (or its inverse)
    nchains++;
    vector<int> sa; stab_canon(CL[cls], rawA, &sa);
    VRec rec = *VIS.get(k); int nb = rec.second;
    printf("CHAIN %d %s g %s\n", nchains, why, mstr(pnorm(mul(Fa, minv(rec.F)))).c_str());
    dump_chain("A", na);
    if (via) printf("CVIRT A W %s via %s dseq %s\n", w2s(CL[cls].w).c_str(), w2s(*via).c_str(), seqstr(*dseq).c_str());
    printf("CSTATE A W %s raw %s sseq %s Fstate %s\n", w2s(CL[cls].w).c_str(), w2s(rawA).c_str(), seqstr(sa).c_str(), mstr(Fa).c_str());
    if (nb >= 0) dump_chain("B", nb);
    W rawB = s2w(VISW[k]); vector<int> sb; stab_canon(CL[cls], rawB, &sb);
    printf("CSTATE B W %s raw %s sseq %s Fstate %s recnode %d\n", w2s(CL[cls].w).c_str(), w2s(rawB).c_str(), seqstr(sb).c_str(), mstr(rec.F).c_str(), nb);
    printf("ENDCHAIN\n");
  };
  // Round 36 (--exacttorus): explored torus families by family key (Lemma K: equal key <=> same frozen family) -> (component, frame)
  unordered_map<string, pair<int, M2>> TFAMKEY; size_t ntexcoinc = 0, ntexskip = 0, ntexspawnskip = 0, ntexwords = 0, ntexhubsep = 0, ntexhubmem = 0;
  auto torus_PQ = [&](const W& w, int& P, int& Q) { int ex, ey; abel(w, ex, ey); P = ex; Q = ey; };
  auto texact_coinc = [&](const char* why, int cls, const W& s, const M2& Fa, const pair<int, M2>& rec, int depth, int ni) {
    string da = mstr(dcoset(Fa)), db = mstr(dcoset(rec.second));
    if (da == db) return;
    ncoinc++; ntexcoinc++; note_g(mul(Fa, minv(rec.second)));
    if ((int)nshow < SHOW) { nshow++; printf("COINCIDENCE (torus family key, %s) state (%s, %s) frames %s vs %s (family explored by component %d), depth %d; g %s; chain%s\n", why, w2s(CL[cls].w).c_str(), w2s(s).c_str(), da.c_str(), db.c_str(), rec.first, depth, mstr(pnorm(mul(Fa, minv(rec.second)))).c_str(), chain_str(ni).c_str()); }
  };
  // switch to s1 as the new frozen relator from a state (Kw, s1) with frame F (node ni); kind 0 non-torus, 1 torus re-entry, 2 hub partner
  auto spawn = [&](size_t ni, const W& Kw, const W& s1, const M2& F, int depth, int kind, const WCanon* pre) {
    WCanon Cl; if (!pre) Cl = wcanon(s1, false); const WCanon& C = pre ? *pre : Cl; if (!C.ok) return;
    { W chk = apply_seq(C.seq, s1); if (canon_cyc(chk) != C.w) { fprintf(stderr, "normalisation check failed (closure)\n"); exit(3); } }
    int id = get_class(C.w, C.minlen);
    W m = apply_seq_cap(C.seq, Kw, 4 * MCAP); if (m.empty() || (int)m.size() > MCAP) { nskipm++; return; }
    M2 Fn = mul(F, minv(seq_mat(C.seq)));
    vector<int> tq; auto sc2 = stab_canon(CL[id], m, CHAINS ? &tq : nullptr); W mc = sc2.first; M2 Fc = pnorm(mul(Fn, minv(sc2.second)));
    string k2 = keyof(id, mc), dc2 = mstr(dcoset(Fc));
    if (EXACTT && CL[id].torus) {   // Round 36: the target torus family is identified by its key
      int P, Q; torus_PQ(CL[id].w, P, Q); string fk = to_string(id) + "#" + torus_famkey(mc, P, Q);
      auto tf = TFAMKEY.find(fk);
      if (tf != TFAMKEY.end()) { texact_coinc("switch", id, mc, Fc, tf->second, depth, (int)ni); ntexspawnskip++; return; }
    }
    VRec* it2 = VIS.get(k2);
    if (it2) {
      if (DCNAME[it2->dc] != dc2) { ncoinc++; note_g(mul(Fc, minv(it2->F))); if ((int)nshow < SHOW) { nshow++; printf("COINCIDENCE state (%s, %s) frames %s vs %s (recorded by node %d), depth %d; chain%s\n", w2s(CL[id].w).c_str(), w2s(mc).c_str(), dc2.c_str(), DCNAME[it2->dc].c_str(), it2->second, depth, chain_str((int)ni).c_str()); }
        if (CHAINS) { W s1c = s1; dump_coinc("switch", (int)ni, id, m, k2, &s1c, &C.seq, pnorm(Fn)); } }
      return;
    }
    string nk = k2 + "#" + dc2;
    if (nodekeys.insert(nk).second) { NODES.push_back({id, mc, Fc, (int)ni, depth, s1, kind, C.seq, tq}); if (kind == 1) { nre++; reTypes["T(2," + to_string(C.minlen - 2) + ")"]++; } if (kind == 2) nrehub++; }
  };
  // ---------------------------------------------------------------- Round 43: checkpoint / restart and the extra-cap pass
  auto tseg0 = chrono::steady_clock::now();   // start of this segment (the --ckpttime trigger); t0 is shifted on --resume (cumulative times)
  string OPTSIG;
  { char ob[4096]; snprintf(ob, sizeof ob, "refs=%s wl=%d bwl=%d L=%d budget=%zu budget2=%zu depth=%d maxnodes=%zu show=%d hub=%d hslack=%d hbudget=%zu reenter=%d twl=%d hubshow=%d redepth=%d exactt=%d symbfs=%d symconnect=%d descend=%d descbudget=%zu mcap=%d bfscap=%d c16=%d e1=%d p3=%d p3budget=%zu chains=%d sig=%d dumpn=%d dumpk=%d slowbfs=%d window=%d canonfast=%d stabcap=%d stablen=%d notorusgiven=%d",
      refs.c_str(), WLMAX, BWL, L, BUDGET, BUDGET2, DEPTH, MAXNODES, SHOW, (int)HUB, HSLACK, HBUDGET, (int)REENTER, TWL, HUBSHOW, REDEPTH, (int)EXACTT, (int)SYMBFS, (int)SYMCONNECT, (int)DESCEND, DESCBUDGET, MCAP, BFSCAP, (int)C16EXACT, (int)E1PRIME, (int)P3EXACT, P3BUDGET, CHAINS, (int)!SIGFILE.empty(), DUMPN, DUMPK, (int)SLOWBFS, (int)WINDOWED, (int)CANONFAST, STABCAP, STABLEN, (int)NOTORUSGIVEN);
    OPTSIG = ob; for (auto& f : files) OPTSIG += " file=" + f; for (auto& n : nodespecs) OPTSIG += " node=" + n; }
  if ((!CKFILE.empty() || !RESUMEFILE.empty()) && CHAINS) { fprintf(stderr, "checkpoints are not supported with --chains\n"); return 1; }
  if ((!CKFILE.empty() || !RESUMEFILE.empty()) && !CAPINL.empty()) { fprintf(stderr, "checkpoints are not supported with --capclsinline\n"); return 1; }
  size_t* CKLOC[] = {&nseed, &nseedT, &nseedbig, &nseedrefl, &nseedreflbad, &nseedcoinc, &nskipm, &nbfs, &nfull, &nst, &nTend[0], &nTend[1], &nTm, &ncoinc, &nesc, &nshow, &nskipcomp,
    &nhubsep, &nhubbfs, &nhubnodes, &nhubpart, &nhubin, &nhubout, &nhubesc, &nhubopen, &nhubshow, &nre, &nrehub, &ntexcoinc, &ntexskip, &ntexspawnskip, &ntexwords, &ntexhubsep, &ntexhubmem, &ndumpseen, &ndump,
    &NTORUSCAP, &NMAXSKIP, &NHUBCHECKFAIL, &BFSFAST_FALLBACK, &NSYM_B, &NSYM_C, &NSYMLONG1, &NSYMLONG2, &NCONNSYM, &NCONNSYMFOUND, &NCONNSYMFALLBACK, &NDESC, &NDESCSHORTER, &NDESCLE, &NDESCPLATEAU, &NDESCSKIP,
    &NDESCLONG, &NDESC120, &NDESC120LE, &NDESC120LE60, &MAXDESC120, &MAXLONG, &BP_WORDS, &BP_ADD, &BP_FMOVE, &BP_BWORDS, &BP_FULLNEED, &BP_FULLSEG, &NP3COMP, &NP3LONG, &NP3SKIP, &NP3FULL, &NP3C16, &NP3WORDS,
    &NC16COMP, &NC16LONG, &NC16SKIP, &NBIGSTATES, &NBIGFULL, &NBIGEXTRA, &NTEXACT, &NTEXACTSEQ, &NTEXACTSHORT};
  const size_t NCKLOC = sizeof(CKLOC) / sizeof(CKLOC[0]);
  map<int, pair<int, int>> EXTRACOMP;   // kind-4 node -> (component, cap)
  size_t NEXTRANEW = 0, NEXTRAOTHER = 0;
  auto ck_save = [&](size_t ninext, const char* why) {
    auto c0 = chrono::steady_clock::now(); double elapsed = chrono::duration<double>(c0 - t0).count();
    CkW o(CKFILE);
    o.tag("AC-ROUND43-CKPT-v1"); o.str(OPTSIG); o.u(ninext); o.raw(&elapsed, sizeof(double));
    o.tag("CL"); o.u(CL.size()); o.u(CL.capacity()); for (auto& K : CL) { o.w(K.w); o.i(K.wl); o.u(K.stabs.size()); for (auto& sg : K.stabs) o.vi(sg); o.i((int)K.torus); }
    o.tag("DC"); o.u(DCNAME.size()); for (auto& d : DCNAME) o.str(d);
    o.tag("NODES"); o.u(NODES.size()); o.u(NODES.capacity()); for (auto& z : NODES) { o.i(z.cls); o.w(z.s); o.m2(z.F); o.i(z.parent); o.i(z.depth); o.w(z.via); o.i(z.kind); o.vi(z.dseq); o.vi(z.tseq); }
    o.tag("VIS"); ck_put_cmap(o, VIS, [&](const VRec& v) { o.i(v.dc); o.i(v.second); o.m2(v.F); });
    o.tag("VISRAW"); ck_put_cmap(o, VISRAW, [&](const int& v) { o.i(v); });
    o.tag("COMPS"); o.u(COMPS.size()); o.u(COMPS.capacity()); for (auto& z : COMPS) { o.i(z.node); o.i(z.cls); o.str(z.minw); o.u(z.size); o.i((int)z.full); }
    o.tag("NODECOMP"); o.u(NODECOMP.capacity()); o.vi(NODECOMP);
    o.tag("ENDS"); o.u(ENDS.size()); for (auto& kv : ENDS) { o.str(kv.first); o.str(kv.second); }
    o.tag("TFAMKEY"); o.u(TFAMKEY.size()); for (auto& kv : TFAMKEY) { o.str(kv.first); o.i(kv.second.first); o.m2(kv.second.second); }
    o.tag("HUBC"); o.u(HUBC.size()); for (auto& kv : HUBC) { o.i(kv.first); o.u(kv.second.size()); for (auto& q : kv.second) { o.i(q.A); o.i(q.B); o.i(q.e); o.i(q.a); o.i(q.kind); o.w(q.t); o.i(q.P); o.m2(q.loc); } }
    o.tag("HUBDONE"); o.u(hubdone.size()); for (auto& x : hubdone) o.str(x);
    auto putSM = [&](const map<string, size_t>& m) { o.u(m.size()); for (auto& kv : m) { o.str(kv.first); o.u(kv.second); } };
    auto putIM = [&](const map<int, size_t>& m) { o.u(m.size()); for (auto& kv : m) { o.i(kv.first); o.u(kv.second); } };
    o.tag("MAPS"); putIM(nodesbydepth); putIM(nodesbykind); putSM(torusTypes); putSM(escByH); putSM(coincByG); putSM(hubClassesMet); putSM(reTypes);
    o.tag("GENS"); o.u(GENS_FOUND.size()); for (auto& g : GENS_FOUND) o.m2(g);
    o.tag("EXTRA"); o.u(EXTRACOMP.size()); for (auto& kv : EXTRACOMP) { o.i(kv.first); o.i(kv.second.first); o.i(kv.second.second); } o.u(NEXTRANEW); o.u(NEXTRAOTHER);
    o.tag("COUNTERS"); o.u(NCKLOC); for (size_t q = 0; q < NCKLOC; q++) o.u(*CKLOC[q]); o.i(nchains);
    o.done();
    double dt = chrono::duration<double>(chrono::steady_clock::now() - c0).count();
    printf("# Round 43: checkpoint written (%s) before node %zu of %zu: %s, %zu bytes, %.1fs; elapsed %.1fs (classes %zu, recorded states %zu, raw words %zu, components %zu, end states %zu)\n",
           why, ninext, NODES.size(), CKFILE.c_str(), o.bytes, dt, elapsed, CL.size(), VIS.size(), VISRAW.size(), COMPS.size(), ENDS.size());
    fprintf(stderr, "# Round 43: checkpoint written before node %zu / %zu, %.0fs\n", ninext, NODES.size(), elapsed);
    fflush(stdout); fflush(stderr);
  };
  auto ck_load = [&]() -> size_t {
    auto c0 = chrono::steady_clock::now();
    CkR r(RESUMEFILE);
    r.tag("AC-ROUND43-CKPT-v1"); string os = r.str();
    if (os != OPTSIG) { fprintf(stderr, "checkpoint: the options differ from those of the run that wrote it:\n  file: %s\n  now:  %s\n", os.c_str(), OPTSIG.c_str()); exit(4); }
    size_t ninext = r.u(); double elapsed; r.raw(&elapsed, sizeof(double));
    r.tag("CL"); { size_t n = r.u(), cap = r.u(); CL.clear(); CLID.clear(); CL.reserve(cap);
      for (size_t q = 0; q < n; q++) { Cls K; K.w = r.w(); K.wl = (int)r.i(); size_t ns = r.u(); for (size_t j = 0; j < ns; j++) K.stabs.push_back(r.vi()); K.torus = r.i() != 0; CL.push_back(K); CLID[CL.back().w] = (int)q; }
      if (CLID.size() != CL.size()) { fprintf(stderr, "checkpoint: duplicate class words\n"); exit(4); } }
    r.tag("DC"); { size_t n = r.u(); DCNAME.clear(); DCID.clear(); for (size_t q = 0; q < n; q++) { DCNAME.push_back(r.str()); DCID[DCNAME.back()] = (int)q; } }
    r.tag("NODES"); { size_t n = r.u(), cap = r.u(); NODES.clear(); NODES.reserve(cap);
      for (size_t q = 0; q < n; q++) { Node z; z.cls = (int)r.i(); z.s = r.w(); z.F = r.m2(); z.parent = (int)r.i(); z.depth = (int)r.i(); z.via = r.w(); z.kind = (int)r.i(); z.dseq = r.vi(); z.tseq = r.vi(); NODES.push_back(std::move(z)); } }
    nodekeys.clear(); size_t n4 = 0;
    for (auto& z : NODES) { if (z.kind == 4) { n4++; continue; } nodekeys.insert(keyof(z.cls, z.s) + "#" + mstr(dcoset(z.F))); }
    if (nodekeys.size() + n4 != NODES.size()) { fprintf(stderr, "checkpoint: node keys not distinct (%zu keys, %zu nodes)\n", nodekeys.size(), NODES.size()); exit(4); }
    r.tag("VIS"); ck_get_cmap(r, VIS, [&]() { VRec v; v.dc = (int)r.i(); v.second = (int)r.i(); v.F = r.m2(); return v; });
    r.tag("VISRAW"); ck_get_cmap(r, VISRAW, [&]() { return (int)r.i(); });
    r.tag("COMPS"); { size_t n = r.u(), cap = r.u(); COMPS.clear(); COMPS.reserve(cap);
      for (size_t q = 0; q < n; q++) { Comp z; z.node = (int)r.i(); z.cls = (int)r.i(); z.minw = r.str(); z.size = r.u(); z.full = r.i() != 0; COMPS.push_back(z); } }
    r.tag("NODECOMP"); { size_t cap = r.u(); NODECOMP.clear(); NODECOMP.reserve(cap); vector<int> v = r.vi(); NODECOMP.insert(NODECOMP.end(), v.begin(), v.end()); }
    r.tag("ENDS"); { size_t n = r.u(); ENDS.clear(); for (size_t q = 0; q < n; q++) { string a = r.str(); string b = r.str(); ENDS.emplace_hint(ENDS.end(), a, b); } if (ENDS.size() != n) { fprintf(stderr, "checkpoint: end states\n"); exit(4); } }
    r.tag("TFAMKEY"); { size_t n = r.u(); TFAMKEY.clear(); for (size_t q = 0; q < n; q++) { string a = r.str(); int c = (int)r.i(); M2 F = r.m2(); TFAMKEY[a] = {c, F}; } }
    r.tag("HUBC"); { size_t n = r.u(); HUBC.clear(); for (size_t q = 0; q < n; q++) { int k = (int)r.i(); size_t m = r.u(); vector<HubP> v; for (size_t j = 0; j < m; j++) { HubP h; h.A = (int)r.i(); h.B = (int)r.i(); h.e = (int)r.i(); h.a = (int)r.i(); h.kind = (int)r.i(); h.t = r.w(); h.P = (int)r.i(); h.loc = r.m2(); v.push_back(h); } HUBC.emplace_hint(HUBC.end(), k, v); } }
    r.tag("HUBDONE"); { size_t n = r.u(); hubdone.clear(); for (size_t q = 0; q < n; q++) hubdone.insert(hubdone.end(), r.str()); }
    auto getSM = [&](map<string, size_t>& m) { m.clear(); size_t n = r.u(); for (size_t q = 0; q < n; q++) { string a = r.str(); m[a] = r.u(); } };
    auto getIM = [&](map<int, size_t>& m) { m.clear(); size_t n = r.u(); for (size_t q = 0; q < n; q++) { int a = (int)r.i(); m[a] = r.u(); } };
    r.tag("MAPS"); getIM(nodesbydepth); getIM(nodesbykind); getSM(torusTypes); getSM(escByH); getSM(coincByG); getSM(hubClassesMet); getSM(reTypes);
    r.tag("GENS"); { size_t n = r.u(); GENS_FOUND.clear(); for (size_t q = 0; q < n; q++) GENS_FOUND.push_back(r.m2()); }
    r.tag("EXTRA"); { size_t n = r.u(); EXTRACOMP.clear(); for (size_t q = 0; q < n; q++) { int a = (int)r.i(); int b = (int)r.i(); int c = (int)r.i(); EXTRACOMP[a] = {b, c}; } NEXTRANEW = r.u(); NEXTRAOTHER = r.u(); }
    r.tag("COUNTERS"); { size_t n = r.u(); if (n != NCKLOC) { fprintf(stderr, "checkpoint: counter list differs\n"); exit(4); } for (size_t q = 0; q < n; q++) *CKLOC[q] = r.u(); nchains = (int)r.i(); }
    r.done();
    t0 = chrono::steady_clock::now() - chrono::duration_cast<chrono::steady_clock::duration>(chrono::duration<double>(elapsed));
    double dt = chrono::duration<double>(chrono::steady_clock::now() - c0).count();
    printf("# Round 43: resumed from checkpoint %s: %zu bytes read in %.1fs; next node %zu of %zu; elapsed before %.1fs (classes %zu, recorded states %zu, raw words %zu, components %zu, end states %zu)\n",
           RESUMEFILE.c_str(), r.bytes, dt, ninext, NODES.size(), elapsed, CL.size(), VIS.size(), VISRAW.size(), COMPS.size(), ENDS.size());
    fprintf(stderr, "# Round 43: resumed before node %zu / %zu (elapsed before %.0fs, load %.1fs)\n", ninext, NODES.size(), elapsed, dt);
    fflush(stdout); fflush(stderr);
    return ninext;
  };
  size_t NI0 = 0;
  if (!RESUMEFILE.empty()) NI0 = ck_load();
  bool ckenddone = false, capdone = false;
  for (size_t ni = NI0; ; ni++) {
    if (ni >= NODES.size()) {   // Round 43: the BFS queue is exhausted
      if (CKEND && !CKFILE.empty() && !ckenddone && ni > NI0) { ckenddone = true; ck_save(ni, "end of the BFS queue"); }
      if (!CAPCLSW.empty() && !capdone) {   // the extra-cap pass: one kind-4 node per component of a listed class
        capdone = true; size_t nadd = 0; set<string> found;
        for (size_t c = 0; c < COMPS.size(); c++) { string cw = w2s(CL[COMPS[c].cls].w); auto it = CAPCLSW.find(cw); if (it == CAPCLSW.end()) continue;
          Node z = NODES[COMPS[c].node]; found.insert(cw);
          if (EXACTT && CL[z.cls].torus) { printf("# Round 43 extracap: class %s is a torus class (exact family), skipped\n", cw.c_str()); continue; }
          auto hc = HUBC.find(z.cls); if (hc != HUBC.end() && !hc->second.empty()) printf("# Round 43 extracap: WARNING class %s is a hub class (%zu partners); hub tests are not repeated\n", cw.c_str(), hc->second.size());
          NODES.push_back({z.cls, z.s, z.F, COMPS[c].node, z.depth, W(), 4, {}, {}}); EXTRACOMP[(int)NODES.size() - 1] = {(int)c, it->second}; nadd++; }
        printf("# Round 43 extracap: BFS queue exhausted after %zu nodes; listed classes %zu, found %zu; components re-explored %zu\n", ni, CAPCLSW.size(), found.size(), nadd);
        for (auto& kv : CAPCLSW) if (!found.count(kv.first)) printf("# Round 43 extracap: WARNING class %s not found\n", kv.first.c_str());
        fflush(stdout);
        if (ni >= NODES.size()) break;
      } else break;
    }
    if (!CKFILE.empty() && ni > NI0 && ((CKNODE > 0 && ni == CKNODE) || (CKTIME > 0 && ni % 500 == 0 && chrono::duration<double>(chrono::steady_clock::now() - tseg0).count() >= CKTIME))) {
      ck_save(ni, CKNODE > 0 && ni == CKNODE ? "--ckptnode" : "--ckpttime"); return 0; }
    Node nd = NODES[ni]; nodesbydepth[nd.depth]++; nodesbykind[nd.kind]++;
    const Cls K = CL[nd.cls];   // copy: get_class() below may reallocate CL
    const bool exactnode = EXACTT && K.torus; string fkey; int TPx = 0, TQx = 0;
    if (exactnode) {   // Round 36: a torus family already enumerated (same key) is the same frozen family (Lemma K): compare frames, skip
      torus_PQ(K.w, TPx, TQx); fkey = to_string(nd.cls) + "#" + torus_famkey(nd.s, TPx, TQx);
      auto tf = TFAMKEY.find(fkey);
      if (tf != TFAMKEY.end()) { NODECOMP.push_back(tf->second.first); texact_coinc("explored", nd.cls, nd.s, pnorm(nd.F), tf->second, nd.depth, (int)ni); nskipcomp++; ntexskip++; continue; }
    }
    if (exactnode && nd.kind == 4) { fprintf(stderr, "--capcls: torus class %s is not supported\n", w2s(K.w).c_str()); exit(3); }
    if (!exactnode && nd.kind != 4) {   // exact skip: the start word lies in a component explored by an earlier BFS of this class
      string rk = keyof(nd.cls, canon_cyc(nd.s));
      int* vr = VISRAW.get(rk);
      if (vr) {
        NODECOMP.push_back(*vr);
        auto sc = stab_canon(K, nd.s); M2 F1 = pnorm(mul(nd.F, minv(sc.second)));
        string k = keyof(nd.cls, sc.first), dc = mstr(dcoset(F1));
        VRec* it = VIS.get(k);
        if (it && DCNAME[it->dc] != dc) {
          ncoinc++; note_g(mul(F1, minv(it->F)));
          if ((int)nshow < SHOW) { nshow++; printf("COINCIDENCE (explored component) state (%s, %s) frames %s vs %s (recorded by node %d), depth %d; chain%s\n", w2s(K.w).c_str(), w2s(sc.first).c_str(), dc.c_str(), DCNAME[it->dc].c_str(), it->second, nd.depth, chain_str((int)ni).c_str()); }
          if (CHAINS) dump_coinc("explored", (int)ni, nd.cls, nd.s, k, nullptr, nullptr, nd.F);
        }
        nskipcomp++; continue;
      }
    }
    W sdesc; bool hasdesc = false, descexpl = false;   // Round 39 (--descend): descended start word, computed once; its component explored
    if (!exactnode && DESCEND && (int)nd.s.size() > L && nd.kind != 4) {
      NDESC++; sdesc = descend_word(K.w, nd.s, L);
      if (nd.s.size() > 120) { NDESC120++; if ((int)sdesc.size() <= L) NDESC120LE++; else if (sdesc.size() <= 60) NDESC120LE60++; if (sdesc.size() > MAXDESC120) MAXDESC120 = sdesc.size(); if (nd.s.size() > MAXLONG) MAXLONG = nd.s.size(); }
      if (sdesc.size() < canon_cyc(nd.s).size()) { hasdesc = true; NDESCSHORTER++; if ((int)sdesc.size() <= L) NDESCLE++;
        int* vr = VISRAW.get(keyof(nd.cls, sdesc));
        if (vr) {   // the descended word (a partner of the start word, same frame) lies in an explored component: compare frames; that
                    // component is not explored again, but the start word's own ball is (it can contain words <= L that are joined to the
                    // start word only through words longer than L, i.e. lie in a different cap-L component)
          NDESCSKIP++; descexpl = true;
          auto sc = stab_canon(K, sdesc); M2 F1 = pnorm(mul(nd.F, minv(sc.second)));
          string k = keyof(nd.cls, sc.first), dc = mstr(dcoset(F1));
          VRec* it = VIS.get(k);
          if (it && DCNAME[it->dc] != dc) {
            ncoinc++; note_g(mul(F1, minv(it->F)));
            if ((int)nshow < SHOW) { nshow++; printf("COINCIDENCE (explored component, descended start word) state (%s, %s) frames %s vs %s (recorded by node %d), depth %d; chain%s\n", w2s(K.w).c_str(), w2s(sc.first).c_str(), dc.c_str(), DCNAME[it->dc].c_str(), it->second, nd.depth, chain_str((int)ni).c_str()); }
          }
        }
      }
    }
    auto tn0 = chrono::steady_clock::now();
    vector<W> fam; vector<K128> exf; bool bfull = false;   // Round 38: the (cap-BFSCAP) ball hit the budget
    if (exactnode) {
      if (!torus_exact_family(TPx, TQx, nd.s, L, exf)) { fprintf(stderr, "exact torus family: normal form shorter than 2 for %s, %s\n", w2s(K.w).c_str(), w2s(nd.s).c_str()); exit(3); }
      nbfs++; nst += exf.size(); ntexwords += exf.size();
      string mw; for (auto& k : exf) { string ws = w2s(unpack_w(k)); if (mw.empty() || ws.size() < mw.size() || (ws.size() == mw.size() && ws < mw)) mw = ws; }
      TFAMKEY[fkey] = {(int)COMPS.size(), pnorm(nd.F)};
      printf("# exact torus family %zu: key %s, start (%s, %s), frame %s (D-coset %s), depth %d, words %zu\n", TFAMKEY.size(), fkey.substr(fkey.find('#') + 1).c_str(), w2s(K.w).c_str(), w2s(nd.s).c_str(), mstr(pnorm(nd.F)).c_str(), mstr(dcoset(nd.F)).c_str(), nd.depth, exf.size());
      NODECOMP.push_back((int)COMPS.size()); COMPS.push_back({(int)ni, nd.cls, mw, exf.size(), false});
      double dt = chrono::duration<double>(chrono::steady_clock::now() - tn0).count(); if (dt > 2.0) fprintf(stderr, "# slow exact torus family node %zu (depth %d kind %d) W %s s %s words %zu %.1fs\n", ni, nd.depth, nd.kind, w2s(K.w).c_str(), w2s(nd.s).c_str(), exf.size(), dt);
    } else if (nd.kind == 4) {   // Round 43 (--capcls): re-explore the component at the listed cap; new words <= L join the component
      auto ec = EXTRACOMP.at((int)ni); int comp = ec.first, capc = ec.second;
      vector<W> f2 = ffam(K.w, nd.s, max(capc, L), BUDGET); bfull = f2.size() >= BUDGET;
      size_t nold = 0, nother = 0; string mw = COMPS[comp].minw;
      for (auto& w : f2) { if ((int)w.size() > L) continue; string rk = keyof(nd.cls, w); int* vr = VISRAW.get(rk);
        if (vr) { if (*vr == comp) nold++; else { nother++; printf("# Round 43 extracap: word %s of class %s lies in component %d (re-explored component %d)\n", w2s(w).c_str(), w2s(K.w).c_str(), *vr, comp); } continue; }
        VISRAW.set(rk, comp); fam.push_back(w); string ws = w2s(w); if (ws.size() < mw.size() || (ws.size() == mw.size() && ws < mw)) mw = ws; }
      nbfs++; nst += fam.size(); if (bfull) nfull++; NEXTRANEW += fam.size(); NEXTRAOTHER += nother;
      COMPS[comp].size += fam.size(); COMPS[comp].minw = mw; if (bfull) COMPS[comp].full = true; NODECOMP.push_back(comp);
      printf("# Round 43 extracap: node %zu re-explores component %d (node %d, depth %d) of class %s from %s at cap %d: ball %zu words%s; words <= L already in the component %zu, in other components %zu, NEW %zu:",
             ni, comp, nd.parent, nd.depth, w2s(K.w).c_str(), w2s(nd.s).c_str(), max(capc, L), f2.size(), bfull ? " (BUDGET HIT)" : "", nold, nother, fam.size());
      for (auto& w : fam) printf(" %s", w2s(w).c_str()); printf("\n"); fflush(stdout);
    } else {
    size_t BX = (BUDGET2 > 0 && nd.depth >= 2) ? BUDGET2 : BUDGET;   // Round 37 diagnostic --budget2 (default off: BX = BUDGET)
    int capx = BFSCAP;
    if (!CAPINL.empty()) { auto ci = CAPINL.find(w2s(K.w)); if (ci != CAPINL.end()) capx = max(capx, ci->second); }   // Round 43 validation
    W sstart = hasdesc ? sdesc : nd.s; bool desc = hasdesc;   // Round 39: descended start word (--descend)
    if (C16EXACT) {   // Round 38: C'(1/6) classes searched (undirected) at the exact cap L + 4m - 1 of Theorem 1 (research/round-38-coverage.md §2)
      auto cm = C16M.find(nd.cls); if (cm == C16M.end()) cm = C16M.emplace(nd.cls, c16_piece(K.w)).first;
      if (cm->second > 0) { int m_ = cm->second, nW = (int)K.w.size(); int E = E1PRIME ? max(2 * m_, max(10 * m_ - nW, 16 * m_ - 2 * nW)) : 4 * m_ - 1;
        int base = max(L, (int)canon_cyc(sstart).size());   // Theorem 1: cap max(|s|, |s'|) + E for the (descended) start word s
        if (base + E <= 60) { capx = max(capx, base + E); NC16COMP++; if (base > L) NC16LONG++; } else NC16SKIP++; } }
    bool p3node = false; int p3cap = 0;   // Round 40 (--p3exact): Theorem 3 cap for P3 classes (C'(1/6) included)
    if (P3EXACT) {
      auto pi = P3INFO.find(nd.cls); if (pi == P3INFO.end()) pi = P3INFO.emplace(nd.cls, piece_info(K.w)).first;
      const PieceInfo& PI = pi->second; int ls = (int)canon_cyc(sstart).size();
      if (!PI.pp && PI.p3) { int base = max(L, ls);
        if (base + PI.Estar <= 60 && ls <= 60 && !(desc && descexpl)) { p3node = true; p3cap = base + PI.Estar; NP3COMP++; if (PI.c16) NP3C16++; if (base > L) NP3LONG++; }
        else NP3SKIP++; }
    }
    if (p3node) {   // Round 40: the start word, then the words <= L of the packed undirected ball of cap max(L, |s'|) + Estar(W) of the
                    // (descended) start word s'; by Theorem 3 this is every partner of length <= L of the start word when the ball is complete
      vector<K128> low; bool fu = false; size_t nb = ball_packed(K.w, sstart, p3cap, P3BUDGET, L, &low, &fu); NP3WORDS += nb; if (fu) { bfull = true; NP3FULL++; }
      unordered_set<K128, KH128> in; W c0 = canon_cyc(nd.s); fam.push_back(c0); if (c0.size() <= 60) in.insert(pack_w(c0));
      for (K128 k : low) if (in.insert(k).second) fam.push_back(unpack_w(k));
    } else
    if (desc) {   // Round 39: the start word first, the words <= L of the start word's own ball, then (unless its component was explored
                  // before) the words <= L of the ball of the descended word; all are partners of the start word
      vector<W> f1 = ffam(K.w, nd.s, max(capx, L), BX); bfull = f1.size() >= BX;
      unordered_set<K128, KH128> in; W c0 = canon_cyc(nd.s); fam.push_back(c0); if (c0.size() <= 60) in.insert(pack_w(c0));   // Round 40: no packed key for words > 60
      for (size_t q = 0; q < f1.size(); q++) if ((int)f1[q].size() <= L && in.insert(pack_w(f1[q])).second) fam.push_back(f1[q]);
      if (!descexpl) { vector<W> f2 = ffam(K.w, sstart, max(capx, L), BX); if (f2.size() >= BX) bfull = true; if (capx > L) { NBIGSTATES += f2.size(); if (f2.size() >= BX) NBIGFULL++; }
        for (size_t q = 0; q < f2.size(); q++) if ((int)f2[q].size() <= L && in.insert(pack_w(f2[q])).second) fam.push_back(f2[q]); }
    } else
    if (capx > L) {   // Round 38: ball of cap capx, words of length <= L (and the start word) processed
      vector<W> f2 = ffam(K.w, nd.s, capx, BX); bfull = f2.size() >= BX; NBIGSTATES += f2.size(); if (bfull) NBIGFULL++;
      fam.reserve(f2.size()); for (size_t q = 0; q < f2.size(); q++) if (q == 0 || (int)f2[q].size() <= L) fam.push_back(f2[q]);
    } else { fam = ffam(K.w, nd.s, L, BX); bfull = fam.size() >= BX; }
    nbfs++; nst += fam.size(); if (bfull) nfull++;
    { double dt = chrono::duration<double>(chrono::steady_clock::now() - tn0).count(); if (dt > 2.0) fprintf(stderr, "# slow BFS node %zu (depth %d kind %d) W %s |W| %zu |s| %zu states %zu %.1fs\n", ni, nd.depth, nd.kind, w2s(K.w).c_str(), K.w.size(), nd.s.size(), fam.size(), dt); }
    { string mw; for (auto& w : fam) { string ws = w2s(w); VISRAW.set(keyof(nd.cls, w), (int)COMPS.size()); if (mw.empty() || ws.size() < mw.size() || (ws.size() == mw.size() && ws < mw)) mw = ws; }
      NODECOMP.push_back((int)COMPS.size()); COMPS.push_back({(int)ni, nd.cls, mw, fam.size(), bfull}); }
    }
    const size_t famsz = exactnode ? exf.size() : fam.size();
    for (size_t q = 0; q < famsz; q++) {
      const W s1 = exactnode ? unpack_w(exf[q]) : fam[q];
      int wlfast = -1; TorusInfo T;
      if (exactnode) { if (fast_is_torus(s1, &wlfast)) { T = torus_info(s1); if (!T.torus) { fprintf(stderr, "fast torus test disagrees with torus_info: %s\n", w2s(s1).c_str()); exit(3); } } }
      else T = torus_info(s1);
      if (T.torus) {
        string ty = "T(" + to_string(T.Q) + "," + to_string(T.P) + ")";
        if (T.Q == 2) {
          M2 R = refl_U(T, nd.F);
          bool ok = in_ref(R); nTend[ok ? 0 : 1]++;
          if (!SIGFILE.empty()) ENDS[w2s(K.w) + "|" + w2s(s1)] = ty + " " + mstr(pnorm(R));
          if (ok && (int)ndump < DUMPN && (ndumpseen++ % (size_t)DUMPK) == 0) { ndump++; printf("END %s %s %s %s\n", w2s(K.w).c_str(), w2s(s1).c_str(), mstr(nd.F).c_str(), mstr(R).c_str()); }
          if (!ok) {
            nesc++; vector<M2> gg = REF; gg.push_back(R); size_t csz = closure(gg, 200).size();
            if (escByH[mstr(pnorm(R))]++ == 0 && GENS_FOUND.size() < 64) GENS_FOUND.push_back(R);
            if ((int)nshow < SHOW) { nshow++; printf("ESCAPE reflection %s of %s (%s) in family of W %s, depth %d, group <D,R> size %s; chain%s END %s\n", mstr(pnorm(R)).c_str(), w2s(s1).c_str(), ty.c_str(), w2s(K.w).c_str(), nd.depth,
                   csz > 200 ? "infinite(>200)" : to_string(csz).c_str(), chain_str((int)ni).c_str(), w2s(s1).c_str()); }
          }
        } else nTm++;
        torusTypes[ty]++;
      }
      if (exactnode) {   // Round 36: the words of an exact slice are distinct and the family is new (key map), nothing to record
        if (nd.depth >= DEPTH || NODES.size() >= MAXNODES) { if (nd.depth < DEPTH) NMAXSKIP++; continue; }   // Round 37: count refusals at the node cap
        if (T.torus) { if (REENTER && T.Q == 2 && T.P + 2 <= TWL && nd.depth < REDEPTH) spawn(ni, K.w, s1, nd.F, nd.depth + 1, 1, nullptr); continue; }
        if (wlfast > BWL) continue;
        WCanon C = wcanon(s1, false); if (!C.ok || C.minlen > BWL) continue;
        spawn(ni, K.w, s1, nd.F, nd.depth + 1, 0, &C);
        continue;
      }
      // record the state (canonical under Stab(W))
      auto sc = stab_canon(K, s1); M2 F1 = pnorm(mul(nd.F, minv(sc.second)));
      string k = keyof(nd.cls, sc.first), dc = mstr(dcoset(F1));
      VRec* it = VIS.get(k);
      if (it) {
        if (DCNAME[it->dc] != dc) {
          ncoinc++; note_g(mul(F1, minv(it->F)));
          if ((int)nshow < SHOW) { nshow++; printf("COINCIDENCE state (%s, %s) frames %s vs %s (recorded by node %d), depth %d; chain%s\n", w2s(K.w).c_str(), w2s(sc.first).c_str(), dc.c_str(), DCNAME[it->dc].c_str(), it->second, nd.depth, chain_str((int)ni).c_str()); }
          if (CHAINS) dump_coinc("bfs", (int)ni, nd.cls, s1, k, nullptr, nullptr, nd.F);
        }
        continue;
      }
      VIS.set(k, VRec{dcid(dc), (int)ni, F1}); if (CHAINS) VISW[k] = w2s(s1);
      if (nd.depth >= DEPTH || NODES.size() >= MAXNODES) { if (nd.depth < DEPTH) NMAXSKIP++; continue; }   // Round 37: count refusals at the node cap
      if (T.torus) {
        if (REENTER && T.Q == 2 && T.P + 2 <= TWL && nd.depth < REDEPTH) spawn(ni, K.w, s1, nd.F, nd.depth + 1, 1, nullptr);
        continue;
      }
      if (wminlen(s1) > BWL) continue;   // Round 35: minimal length before the level search (same decision)
      WCanon C = wcanon(s1, false); if (!C.ok || C.minlen > BWL) continue;
      spawn(ni, K.w, s1, nd.F, nd.depth + 1, 0, &C);
    }
    // hub-family teleport
    if (HUB) {
      auto hit = HUBC.find(nd.cls);
      if (hit == HUBC.end()) { hit = HUBC.emplace(nd.cls, hub_partners(K.w)).first; if (!hit->second.empty()) hubClassesMet[w2s(K.w)] = hit->second.size(); }
      const vector<HubP>& HP = hit->second;
      if (!HP.empty()) {
        nhubnodes++;
        unordered_set<string> famset; bool fsb = false; TorusInfo KT = torus_info(K.w);
        for (auto& p : HP) {
          M2 R = mul(mul(nd.F, p.loc), minv(nd.F)); nhubpart++;
          if (in_ref(R)) { nhubin++; continue; }
          nhubout++;
          string hk = to_string(nd.cls) + "|" + w2s(canon_cyc(nd.s)) + "|" + w2s(p.t);
          if (!hubdone.insert(hk).second) continue;
          if (exactnode) {   // Round 36: membership of t in the torus family decided exactly by the family key (Lemma K, both ways)
            bool memk = torus_famkey(p.t, TPx, TQx) == fkey.substr(fkey.find('#') + 1);
            if (!memk) { nhubsep++; ntexhubsep++; if ((int)nhubshow < HUBSHOW && nhubsep <= 20) { nhubshow++; printf("HUBSEP %s %s %s R %s T(2,%d): family keys differ (exact, Lemma K)\n", w2s(K.w).c_str(), w2s(nd.s).c_str(), w2s(p.t).c_str(), mstr(pnorm(R)).c_str(), p.P); } continue; }
            ntexhubmem++;
          }
          if (!fsb && !exactnode) { for (auto& w : fam) famset.insert(w2s(w)); fsb = true; }
          bool mem = exactnode ? true : famset.count(w2s(p.t)) > 0; int dist = mem ? 0 : -2; int Lh = max((int)nd.s.size(), (int)p.t.size()) + HSLACK;
          bool ballcomplete = (BFSCAP > L) ? !bfull : fam.size() < BUDGET;   // Round 38: with --bfscap the big ball decides
          if (!mem && KT.torus) {   // torus frozen relator x^P y^Q (canonical): exact negative test in Gbar = Z/P * Z/Q
            int l1 = gbar_len(nd.s, KT.P, KT.Q), l2 = gbar_len(p.t, KT.P, KT.Q);
            if (l1 != l2) { nhubsep++; if ((int)nhubshow < HUBSHOW && nhubsep <= 20) { nhubshow++; printf("HUBSEP %s %s %s R %s T(2,%d): Gbar=Z/%d*Z/%d syllable lengths %d vs %d (not conjugate)\n", w2s(K.w).c_str(), w2s(nd.s).c_str(), w2s(p.t).c_str(), mstr(pnorm(R)).c_str(), p.P, KT.P, KT.Q, l1, l2); } continue; }
          }
          if (!mem && !(ballcomplete && Lh <= L)) { dist = fconnect(K.w, nd.s, p.t, Lh, HBUDGET, nullptr); mem = dist >= 0; nhubbfs++; }
          vector<M2> gg = REF; gg.push_back(R); size_t csz = closure(gg, 200).size();
          if (mem) {
            nhubesc++; if (escByH[mstr(pnorm(R))]++ == 0 && GENS_FOUND.size() < 64) GENS_FOUND.push_back(R);
            if ((int)nhubshow < HUBSHOW) { nhubshow++; printf("HUBESC reflection %s of %s (T(2,%d), %s A,B,e,a=%d,%d,%d,%d) in Fam(W %s, [s %s]) frame %s, %s, depth %d, <D,R> %s; chain%s\n", mstr(pnorm(R)).c_str(), w2s(p.t).c_str(), p.P, p.kind ? "t'" : "t", p.A, p.B, p.e, p.a, w2s(K.w).c_str(), w2s(nd.s).c_str(), mstr(nd.F).c_str(), dist == 0 ? "in BFS ball" : ("frozen distance " + to_string(dist)).c_str(), nd.depth, csz > 200 ? "infinite(>200)" : to_string(csz).c_str(), chain_str((int)ni).c_str()); }
            if (REENTER && nd.depth < DEPTH && nd.depth < REDEPTH && NODES.size() >= MAXNODES) NMAXSKIP++;   // Round 37
            if (REENTER && nd.depth < DEPTH && nd.depth < REDEPTH && NODES.size() < MAXNODES && p.P + 2 <= TWL) spawn(ni, K.w, p.t, nd.F, nd.depth + 1, 2, nullptr);
          } else {
            nhubopen++;
            if ((int)nhubshow < HUBSHOW) { nhubshow++; printf("HUBOPEN %s %s %s R %s F %s T(2,%d) %s A,B,e,a=%d,%d,%d,%d depth %d <D,R> %s (not found: %s)\n", w2s(K.w).c_str(), w2s(nd.s).c_str(), w2s(p.t).c_str(), mstr(pnorm(R)).c_str(), mstr(nd.F).c_str(), p.P, p.kind ? "t'" : "t", p.A, p.B, p.e, p.a, nd.depth, csz > 200 ? "infinite(>200)" : to_string(csz).c_str(), (ballcomplete && Lh <= L) ? ("not in the complete L-ball component, L " + to_string(L)).c_str() : ("partner cap " + to_string(Lh) + ", budget " + to_string(HBUDGET)).c_str()); }
          }
        }
      }
    }
    { double dt = chrono::duration<double>(chrono::steady_clock::now() - tn0).count(); if (dt > 5.0) fprintf(stderr, "# slow node %zu (depth %d kind %d) W %s |s| %zu states %zu %.1fs\n", ni, nd.depth, nd.kind, w2s(K.w).c_str(), nd.s.size(), fam.size(), dt); }
    if (ni % 500 == 499) { double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count(); fprintf(stderr, "# node %zu / %zu, %.0fs\n", ni + 1, NODES.size(), el); }
  }
  double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  if (!CAPCLSW.empty()) printf("# Round 43 extracap: re-explorations %zu, new words <= L added to their components %zu, words met in other components %zu\n", EXTRACOMP.size(), NEXTRANEW, NEXTRAOTHER);
  if (!DUMPCLS.empty()) { FILE* fo = fopen(DUMPCLS.c_str(), "w"); map<int, pair<int, int>> info; for (auto& n : NODES) { auto it = info.find(n.cls); if (it == info.end()) info[n.cls] = {n.depth, 1}; else { it->second.first = min(it->second.first, n.depth); it->second.second++; } }
    for (auto& kv : info) fprintf(fo, "%s %d %d %d\n", w2s(CL[kv.first].w).c_str(), CL[kv.first].wl, kv.second.first, kv.second.second); fclose(fo); }
  printf("# nodes %zu (by depth:", NODES.size()); for (auto& kv : nodesbydepth) printf(" %d:%zu", kv.first, kv.second);
  printf("; by kind:"); for (auto& kv : nodesbykind) printf(" %s:%zu", kv.first == 0 ? "plain" : kv.first == 1 ? "torus-reentry" : kv.first == 2 ? "hub-reentry" : kv.first == 4 ? "extracap" : "given", kv.second);
  printf("), classes %zu, frozen-family searches %zu (hit budget: %zu; skipped as explored components: %zu), states %zu, recorded states %zu\n", CL.size(), nbfs, nfull, nskipcomp, nst, VIS.size());
  printf("# torus states met:"); for (auto& kv : torusTypes) printf(" %s:%zu", kv.first.c_str(), kv.second); printf("\n");
  if (REENTER) { printf("# torus re-entry nodes created %zu (hub partners %zu):", nre, nrehub); for (auto& kv : reTypes) printf(" %s:%zu", kv.first.c_str(), kv.second); printf("\n"); }
  if (HUB) { printf("# hub classes met %zu; hub nodes %zu; Lemma-S T(2,.) partner tests %zu: R in D %zu, R outside D %zu -> member (HUBESC) %zu, separated exactly in Gbar (torus W) %zu, undecided (HUBOPEN) %zu; extra membership searches %zu; hub reading checks failed %zu\n", hubClassesMet.size(), nhubnodes, nhubpart, nhubin, nhubout, nhubesc, nhubsep, nhubopen, nhubbfs, NHUBCHECKFAIL);
    size_t c = 0; printf("# hub classes (first 30):"); for (auto& kv : hubClassesMet) { if (c++ >= 30) break; printf(" %s(%zu)", kv.first.c_str(), kv.second); } printf("\n"); }
  printf("# torus tests stopped at the level cap (non-torus): %zu\n", NTORUSCAP);
  printf("# Round 37: states not expanded because the node cap --maxnodes %zu was reached: %zu%s\n", MAXNODES, NMAXSKIP, NMAXSKIP ? " (NOT A CLOSURE)" : "");
  if (BFSCAP > L || C16EXACT) printf("# Round 38: --bfscap %d, --c16exact %d: non-torus frozen families searched inside larger balls (C'(1/6) components at cap L+4m-1: %zu), words of length <= %d processed; ball states %zu, balls at the budget %zu%s\n", BFSCAP, (int)C16EXACT, NC16COMP, L, NBIGSTATES, NBIGFULL, NBIGFULL ? " (NOT EXHAUSTIVE AT THE CAP)" : "");
  if (SYMBFS) printf("# Round 38: undirected frozen search (--symbfs): states first reached by B-moves %zu, by (D') moves %zu\n", NSYM_B, NSYM_C);
  if (SYMBFS) printf("# Round 39: undirected searches from start words longer than 60: singleton balls (|s| > cap + |W|) %zu, directed fallback %zu\n", NSYMLONG1, NSYMLONG2);
  if (P3EXACT) printf("# Round 40: --p3exact (Theorem 3 caps, packed balls, budget %zu): P3 components searched at cap max(L, |s'|) + Estar: %zu (C'(1/6) among them %zu; start word longer than L %zu), balls at the budget %zu (NOT EXACT there), ball words %zu; P3 components not searched at the Theorem 3 cap (cap > 60, start word > 60, or descended word in an explored component) %zu\n", P3BUDGET, NP3COMP, NP3C16, NP3LONG, NP3FULL, NP3WORDS, NP3SKIP);
  if (DESCEND) printf("# Round 40: greedy descent steps on start words longer than 60 letters: %zu; nodes with a start word longer than 120 letters (--mcap %d) %zu (longest %zu): descended to length <= L %zu, to length L+1..60 %zu, longest descended word %zu\n", NDESCLONG, MCAP, NDESC120, MAXLONG, NDESC120LE, NDESC120LE60, MAXDESC120);
  if (DESCEND) printf("# Round 39: descent of start words longer than L (--descend, plateau budget %zu): nodes %zu, shortened %zu, to length <= L %zu, plateau steps %zu, descended word in an explored component (not re-explored) %zu\n", DESCBUDGET, NDESC, NDESCSHORTER, NDESCLE, NDESCPLATEAU, NDESCSKIP);
  if (C16EXACT) printf("# Round 39: --c16exact caps with %s; C'(1/6) components searched at cap max(L, |start|) + E: %zu (start word longer than L: %zu); C'(1/6) components whose cap would exceed 60 (searched at the default cap, not exact): %zu\n", E1PRIME ? "E(W) of Theorem 1'" : "E = 4m - 1", NC16COMP, NC16LONG, NC16SKIP);
  if (EXACTT) printf("# exact torus families (Round 36): enumerated %zu (start word longer than every partner bound: %zu), words %zu, block sequences %zu; re-entries into a known family skipped %zu, spawns into a known family %zu, torus-key coincidences outside D %zu; hub partners decided by key: members %zu, separated %zu; precomputed torus levels %zu words (P+Q <= %d, levels over the cap %zu)\n",
                  NTEXACT, NTEXACTSHORT, ntexwords, NTEXACTSEQ, ntexskip, ntexspawnskip, ntexcoinc, ntexhubmem, ntexhubsep, TLEVELS.size(), TLEVELMAX, TLEVELBIG);
  printf("# T(2,P) end states: reflection in D %zu, OUTSIDE D %zu; T(m,n) (m,n>=3) end states %zu; frame coincidences outside D %zu; new frozen states skipped (old relator longer than %d in the new frame) %zu; time %.1fs\n", nTend[0], nTend[1], nTm, ncoinc, MCAP, nskipm, el);
  for (auto& kv : escByH) printf("# escapes with reflection %s : %zu\n", kv.first.c_str(), kv.second);
  { vector<pair<size_t, string>> v; for (auto& kv : coincByG) v.push_back({kv.second, kv.first}); sort(v.rbegin(), v.rend());
    printf("# distinct coincidence elements g = F' F^-1: %zu; most frequent:", v.size()); for (size_t i = 0; i < v.size() && i < 8; i++) printf(" [%s]x%zu", v[i].second.c_str(), v[i].first); printf("\n");
    if (!GENS_FOUND.empty()) { vector<M2> gg = REF; for (auto& g : GENS_FOUND) gg.push_back(g); size_t csz = closure(gg, 500).size();
      printf("# group generated by D and the first %zu elements found (escape reflections, coincidence elements): %s\n", GENS_FOUND.size(), csz > 500 ? "INFINITE (closure > 500)" : ("finite, order " + to_string(csz)).c_str()); } }
  // ---------------------------------------------------------------- Round 35: Stab(W) as explicit finite groups
  map<int, vector<pair<M2, vector<int>>>> STABG;   // class -> elements (matrix, generator sequence), identity first; empty if > 96
  auto stab_group = [&](int cls) -> const vector<pair<M2, vector<int>>>& {
    if (CL[cls].stabs.empty()) { static const vector<pair<M2, vector<int>>> TRIV = {{I2, {}}}; return TRIV; }   // Round 43: no cache entry for trivial Stab (memory)
    auto it = STABG.find(cls); if (it != STABG.end()) return it->second;
    vector<pair<M2, vector<int>>> el = {{I2, {}}};
    const Cls& K = CL[cls];
    for (size_t i = 0; i < el.size() && el.size() <= 96; i++) for (auto& sg : K.stabs) {
      M2 m = mul(seq_mat(sg), el[i].first); bool seen = false; for (auto& e : el) if (meq(e.first, m)) { seen = true; break; }
      if (!seen) { vector<int> q = el[i].second; for (int g : sg) q.push_back(g); el.push_back({m, q}); }
    }
    if (el.size() > 96) el.clear();
    return STABG[cls] = el;
  };
  auto dcoset2 = [&](int cls, const M2& F) -> string {   // representative of D F mu(Stab W) (double coset); "?" if Stab infinite
    const auto& G = stab_group(cls); if (G.empty()) return "?";
    M2 best = pnorm(F); bool first = true;
    for (auto& d : REF) for (auto& h : G) { M2 c = pnorm(mul(mul(d, F), h.first)); if (first || make_tuple(c.a, c.b, c.c, c.d) < make_tuple(best.a, best.b, best.c, best.d)) { best = c; first = false; } }
    return mstr(best);
  };
  if (!SIGFILE.empty()) {
    FILE* fo = fopen(SIGFILE.c_str(), "w");
    fprintf(fo, "# round35_closure_open signature: wl %d bwl %d L %d budget %zu depth %d reenter %d twl %d hub %d\n", WLMAX, BWL, L, BUDGET, DEPTH, (int)REENTER, TWL, (int)HUB);
    for (size_t c = 0; c < COMPS.size(); c++) { const Comp& z = COMPS[c]; fprintf(fo, "C %zu %s %s size %zu full %d coset %s dcoset2 %s node %d\n", c, w2s(CL[z.cls].w).c_str(), z.minw.c_str(), z.size, (int)z.full, mstr(dcoset(NODES[z.node].F)).c_str(), dcoset2(z.cls, NODES[z.node].F).c_str(), z.node); }
    for (size_t n = 0; n < NODES.size(); n++) { const Node& z = NODES[n]; fprintf(fo, "N %zu kind %d depth %d %s %s coset %s comp %d parent %d\n", n, z.kind, z.depth, w2s(CL[z.cls].w).c_str(), w2s(z.s).c_str(), mstr(dcoset(z.F)).c_str(), n < NODECOMP.size() ? NODECOMP[n] : -1, z.parent); }
    for (auto& kv : ENDS) fprintf(fo, "E %s %s\n", kv.first.c_str(), kv.second.c_str());
    fclose(fo);
    // Round 43: the two counts without string sets (the sets of Round 40 exceeded the 3 GB limit after the V20b bwl 27 BFS: std::bad_alloc after the files were written)
    vector<char> clsseen(CL.size(), 0); size_t ncls = 0; vector<pair<int, string>> cc2v; cc2v.reserve(COMPS.size());
    for (auto& z : COMPS) { if (!clsseen[z.cls]) { clsseen[z.cls] = 1; ncls++; } cc2v.push_back({z.cls, dcoset2(z.cls, NODES[z.node].F)}); }
    sort(cc2v.begin(), cc2v.end()); size_t ncc2 = unique(cc2v.begin(), cc2v.end()) - cc2v.begin(); vector<pair<int, string>>().swap(cc2v); vector<char>().swap(clsseen);
    printf("# signature: components %zu (budget-full %zu), classes with a component %zu, (class, double coset D F Stab(W)) pairs %zu, distinct T(2,.) end states %zu, nodes not processed (depth/maxnodes) %zu\n",
           COMPS.size(), (size_t)count_if(COMPS.begin(), COMPS.end(), [](const Comp& z) { return z.full; }), ncls, ncc2, ENDS.size(), NODES.size() - NODECOMP.size());
  }
  // ---------------------------------------------------------------- Round 35: cross-component family test (loops through longer frozen runs)
  // Two components (W, s1) [frame F1], (W, s2) [frame F2] of one class, tau in Stab(W): if tau(s1) ~ s2^{+-1} in G_W (Lemma D),
  // then g = F2 mu(tau) F1^-1 lies in S^(U).  For every (c1, c2, tau) with g outside D a bidirectional frozen BFS with cap
  // FAMTEST_L (> L) is run; a connection is an exact escape (FAMESC); otherwise the triple stays FAMOPEN (not decided).
  if (FAMTEST_L > 0) {
    map<int, vector<int>> bycls; for (size_t c = 0; c < COMPS.size(); c++) bycls[COMPS[c].cls].push_back((int)c);
    size_t ntri = 0, nneed = 0, nesc2 = 0, nopen2 = 0, ninf = 0, nskipcap = 0, nsepT = 0; auto tf0 = chrono::steady_clock::now();
    for (auto& kv : bycls) {
      const auto& G = stab_group(kv.first);
      if (G.empty()) {   // Round 37: write the class for the decision procedure (round37_exact_infstab.py) instead of only counting it
        ninf++;
        if (!INFSTABFILE.empty()) {
          static FILE* fi = nullptr; if (!fi) { fi = fopen(INFSTABFILE.c_str(), "w"); fprintf(fi, "# round37_exact_open INFSTAB blocks: wl %d bwl %d L %d exacttorus %d\nREF", WLMAX, BWL, L, (int)EXACTT); for (auto& m : REF) fprintf(fi, " %s", mstr(m).c_str()); fprintf(fi, "\n"); }
          const Cls& K = CL[kv.first];
          fprintf(fi, "INFSTAB W %s wl %d components %zu\n", w2s(K.w).c_str(), K.wl, kv.second.size());
          for (auto& sg : K.stabs) fprintf(fi, "STAB %s %s\n", seqstr(sg).c_str(), mstr(seq_mat(sg)).c_str());
          for (int c : kv.second) { const Comp& z = COMPS[c]; const Node& nz = NODES[z.node]; fprintf(fi, "COMP %d s %s F %s size %zu full %d node %d depth %d kind %d\n", c, w2s(nz.s).c_str(), mstr(nz.F).c_str(), z.size, (int)z.full, z.node, nz.depth, nz.kind); }
          fprintf(fi, "END\n"); fflush(fi);
        }
        printf("INFSTAB class %s (WL %d, %zu components, %zu Stab generators): not enumerable by the family test%s\n", w2s(CL[kv.first].w).c_str(), CL[kv.first].wl, kv.second.size(), CL[kv.first].stabs.size(), INFSTABFILE.empty() ? " (use --infstab FILE)" : ", written for round37_exact_infstab.py");
        continue;
      }
      const W& Wc = CL[kv.first].w;
      for (size_t i = 0; i < kv.second.size(); i++) for (size_t j = i; j < kv.second.size(); j++) {
        const Comp& c1 = COMPS[kv.second[i]]; const Comp& c2 = COMPS[kv.second[j]];
        const Node& n1 = NODES[c1.node]; const Node& n2 = NODES[c2.node];
        for (auto& h : G) {
          ntri++;
          M2 g = mul(mul(n2.F, h.first), minv(n1.F));
          if (in_ref(g)) continue;
          nneed++;
          if ((int)nneed > FAMTEST_MAX) { nskipcap++; continue; }
          W ts = n1.s; for (int q : h.second) ts = gen_subst(q, ts); cyc_reduce(ts);
          int d;
          if (EXACTT && CL[kv.first].torus) {   // Round 36: exact decision in a torus family (Lemma K): equal keys <=> same family
            int P, Q; torus_PQ(Wc, P, Q); d = torus_famkey(ts, P, Q) == torus_famkey(n2.s, P, Q) ? 0 : -1;
            if (d < 0) { nsepT++; continue; }
          } else { vector<W> fpath; d = fconnect(Wc, ts, n2.s, FAMTEST_L, FAMTEST_B, SYMCONNECT ? &fpath : nullptr);
            if (d >= 0 && SYMCONNECT) { printf("FAMESCPATH W %s s1 %s tau %s -> %s s2 %s g %s path", w2s(Wc).c_str(), w2s(n1.s).c_str(), seqstr(h.second).c_str(), w2s(ts).c_str(), w2s(n2.s).c_str(), mstr(pnorm(g)).c_str()); for (auto& q : fpath) printf(" %s", w2s(q).c_str()); printf("\n"); } }
          if (d >= 0) { nesc2++; printf("FAMESC W %s comps %d %d tau %s g %s distance %d (cap %d)\n", w2s(Wc).c_str(), kv.second[i], kv.second[j], seqstr(h.second).c_str(), mstr(pnorm(g)).c_str(), d, FAMTEST_L); }
          else { nopen2++; if ((int)nopen2 <= FAMTEST_SHOW) printf("FAMOPEN W %s s1 %s tau %s -> %s s2 %s g %s (cap %d, budget %zu)\n", w2s(Wc).c_str(), w2s(n1.s).c_str(), seqstr(h.second).c_str(), w2s(ts).c_str(), w2s(n2.s).c_str(), mstr(pnorm(g)).c_str(), FAMTEST_L, FAMTEST_B); }
        }
      }
    }
    double tf = chrono::duration<double>(chrono::steady_clock::now() - tf0).count();
    printf("# family test (cap %d, budget %zu): classes %zu (Stab infinite/large: %zu), (component pair, tau) triples %zu, with g outside D %zu: connected (FAMESC) %zu, not connected (FAMOPEN) %zu, skipped by --famtestmax %zu; %.1fs\n", FAMTEST_L, FAMTEST_B, bycls.size(), ninf, ntri, nneed, nesc2, nopen2, nskipcap, tf);
    if (EXACTT) printf("# family test, torus classes (exact keys): separated exactly %zu (not counted as FAMOPEN)\n", nsepT);
  }
  if (SYMCONNECT) printf("# Round 39: undirected frozen_connect (--symconnect; hub searches and family test): searches %zu, connected %zu, fallbacks to the directed search (words > 60) %zu\n", NCONNSYM, NCONNSYMFOUND, NCONNSYMFALLBACK);
  return 0;
}
