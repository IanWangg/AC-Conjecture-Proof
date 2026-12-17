#!/usr/bin/env python3
"""Round 57, track en: checkpoint / resume for the guarded closure engine (research/round-57-en.md §2).

Input: the guarded engine source written by experiments/round48_en_guard.py from experiments/round40_en_open.cpp (the
engine of every Round 48-56 raised-cap closure).  Output: a copy with three new options
  --stopafter SEC  at the start of a node iteration, once SEC seconds have passed in this segment, the complete closure state
                   (nodes, classes, D-coset names, visited-state tables VIS / VISRAW, node keys, exact torus family keys,
                   components, end states, hub data, every counter of the loop and the global counters) is written to the
                   --ckpt file and the loop is left; the end-of-run code then reports, writes the signature, the class dump
                   and runs the family test on the PARTIAL data (every node and component reported is genuine, but the
                   closure is not finished), and the program exits with code 7;
  --ckpt FILE      where the checkpoint is written (FILE.tmp first, then renamed);
  --stopmem MB     also stop (same checkpoint) as soon as the address space of the process exceeds MB megabytes (checked
                   every 256 nodes; under `ulimit -v` the engine would otherwise die on an allocation failure);
                   a file FILE.stop next to the --ckpt file stops the segment the same way (checked every 256 nodes);
  --resume FILE    after the (deterministic) seeding, the whole state is replaced by the checkpoint and the loop continues at
                   the saved node index.  The engine parameters stored in the checkpoint must equal the current ones.
The closure loop itself is not changed; a resumed run processes exactly the nodes the uninterrupted run would process, in the
same order, with the same tables (validated in the report: identical signatures, class dumps and summary lines on test runs).
Every substitution is checked (exact number of matches), as in round48_en_guard.py.
usage: python3 round57_en_ckpt.py ENGINE_G48.cpp OUT.cpp"""
import sys
src = open(sys.argv[1]).read()
out = src

def sub(pat, rep, count_expected=1):
    global out
    n = out.count(pat)
    if n != count_expected:
        sys.exit(f"pattern {pat[:80]!r}: {n} matches, expected {count_expected}")
    out = out.replace(pat, rep)

# 1. globals and binary helpers (before struct Node)
HELPERS = r'''// ---------------------------------------------------------------- Round 57: checkpoint / resume (round57_en_ckpt.py)
#include <unistd.h>
static string CKPTFILE, RESUMEFILE; static double STOPAFTER = 0, STOPMEM = 0;
static double ck_vm_mb() { FILE* f = fopen("/proc/self/statm", "r"); if (!f) return 0; unsigned long long a = 0; if (fscanf(f, "%llu", &a) != 1) a = 0; fclose(f); return (double)a * (double)sysconf(_SC_PAGESIZE) / 1048576.0; }
struct CkOut { FILE* f; void raw(const void* p, size_t n) { if (n && fwrite(p, 1, n, f) != n) { fprintf(stderr, "FATAL: checkpoint write failed\n"); exit(6); } } };
struct CkIn { FILE* f; void raw(void* p, size_t n) { if (n && fread(p, 1, n, f) != n) { fprintf(stderr, "FATAL: checkpoint read failed (truncated file?)\n"); exit(6); } } };
template <class T> static void ckw(CkOut& o, const T& v) { static_assert(std::is_trivially_copyable<T>::value, "POD"); o.raw(&v, sizeof v); }
template <class T> static void ckr(CkIn& r, T& v) { static_assert(std::is_trivially_copyable<T>::value, "POD"); r.raw(&v, sizeof v); }
static void ckws(CkOut& o, const string& s) { size_t n = s.size(); ckw(o, n); o.raw(s.data(), n); }
static void ckrs(CkIn& r, string& s) { size_t n; ckr(r, n); s.assign(n, '\0'); r.raw(&s[0], n); }
template <class T> static void ckwv(CkOut& o, const vector<T>& v) { size_t n = v.size(); ckw(o, n); o.raw(v.data(), n * sizeof(T)); }
template <class T> static void ckrv(CkIn& r, vector<T>& v) { size_t n; ckr(r, n); v.resize(n); r.raw(v.data(), n * sizeof(T)); }
template <class V> static void ckw_cmap(CkOut& o, const CMap<V>& m) {
  size_t cap = m.keys.size(), cnt = 0; for (size_t i = 0; i < cap; i++) if (m.keys[i] != 0) cnt++;
  ckw(o, cap); ckw(o, m.n); ckw(o, cnt);
  for (size_t i = 0; i < cap; i++) if (m.keys[i] != 0) { ckw(o, m.keys[i]); ckw(o, m.vals[i]); }
  size_t nb = m.big.size(); ckw(o, nb); for (auto& kv : m.big) { ckws(o, kv.first); ckw(o, kv.second); } }
template <class V> static void ckr_cmap(CkIn& r, CMap<V>& m) {
  size_t cap, n, cnt; ckr(r, cap); ckr(r, n); ckr(r, cnt);
  m.keys.assign(cap, 0); m.vals.assign(cap, V()); m.mask = cap - 1; m.n = n; m.big.clear();
  for (size_t i = 0; i < cnt; i++) { K128 k; V v; ckr(r, k); ckr(r, v); size_t h = m.slot(k); if (m.keys[h] != 0) { fprintf(stderr, "FATAL: checkpoint: duplicate key\n"); exit(6); } m.keys[h] = k; m.vals[h] = v; }
  size_t nb; ckr(r, nb); for (size_t i = 0; i < nb; i++) { string k; V v; ckrs(r, k); ckr(r, v); m.big[k] = v; } }
static void ckw_smap(CkOut& o, const map<string, size_t>& m) { size_t n = m.size(); ckw(o, n); for (auto& kv : m) { ckws(o, kv.first); ckw(o, kv.second); } }
static void ckr_smap(CkIn& r, map<string, size_t>& m) { m.clear(); size_t n; ckr(r, n); for (size_t i = 0; i < n; i++) { string k; size_t v; ckrs(r, k); ckr(r, v); m[k] = v; } }
static void ckw_imap(CkOut& o, const map<int, size_t>& m) { size_t n = m.size(); ckw(o, n); for (auto& kv : m) { ckw(o, kv.first); ckw(o, kv.second); } }
static void ckr_imap(CkIn& r, map<int, size_t>& m) { m.clear(); size_t n; ckr(r, n); for (size_t i = 0; i < n; i++) { int k; size_t v; ckr(r, k); ckr(r, v); m[k] = v; } }
static void ckw_sset(CkOut& o, const set<string>& m) { size_t n = m.size(); ckw(o, n); for (auto& k : m) ckws(o, k); }
static void ckr_sset(CkIn& r, set<string>& m) { m.clear(); size_t n; ckr(r, n); for (size_t i = 0; i < n; i++) { string k; ckrs(r, k); m.insert(m.end(), k); } }
// global counters of the engine (all of them; caches such as REVTABS, TBLOCKS, C16M are pure functions of their keys)
#define CK_GLOBALS(X) X(NTORUSCAP) X(NMAXSKIP) X(NSYM_B) X(NSYM_C) X(NSYMLONG1) X(NSYMLONG2) X(NCONNSYM) X(NCONNSYMFOUND) X(NCONNSYMFALLBACK) \
  X(NDESC) X(NDESCSHORTER) X(NDESCLE) X(NDESCPLATEAU) X(NDESCSKIP) X(NC16COMP) X(NC16LONG) X(NC16SKIP) X(NBIGSTATES) X(NBIGFULL) X(NBIGEXTRA) \
  X(NTEXACT) X(NTEXACTSEQ) X(NTEXACTSHORT) X(NTEXLONG48) X(NLONGTORUS40) X(NLONGTORUS40T) X(BFSFAST_FALLBACK) X(NHUBCHECKFAIL)
'''
sub("struct Node { int cls; W s; M2 F; int parent; int depth; W via; int kind; vector<int> dseq, tseq; };",
    HELPERS + "struct Node { int cls; W s; M2 F; int parent; int depth; W via; int kind; vector<int> dseq, tseq; };")

# 2. options
sub('    else if (a == "--exacttorus") EXACTT = true;',
    '    else if (a == "--ckpt") CKPTFILE = nx();            // Round 57: checkpoint file\n'
    '    else if (a == "--stopafter") STOPAFTER = stod(nx()); // Round 57: checkpoint and stop after this many seconds of the segment\n'
    '    else if (a == "--resume") RESUMEFILE = nx();        // Round 57: continue from a checkpoint\n'
    '    else if (a == "--stopmem") STOPMEM = stod(nx());     // Round 57: checkpoint and stop above this address-space size (MB)\n'
    '    else if (a == "--exacttorus") EXACTT = true;')

# 3. save / load around the closure loop
LOOP = "  for (size_t ni = 0; ni < NODES.size(); ni++) {\n    Node nd = NODES[ni]; nodesbydepth[nd.depth]++; nodesbykind[nd.kind]++;"
SAVELOAD = r'''  // ---------------------------------------------------------------- Round 57: checkpoint / resume of the closure loop
  if (CHAINS || !VISW.empty() || !ROOTORIG.empty()) { if (!CKPTFILE.empty() || !RESUMEFILE.empty()) { fprintf(stderr, "checkpointing is not supported with --chains\n"); return 1; } }
  const u64 CKMAGIC = 0x52353745'4e434b31ULL;   // "R57ENCK1"
  auto ckparams = [&]() { char b[512]; snprintf(b, sizeof b, "wl %d bwl %d L %d budget %zu budget2 %zu depth %d maxnodes %zu hub %d hslack %d hbudget %zu reenter %d redepth %d twl %d exacttorus %d symbfs %d symconnect %d descend %d mcap %d bfscap %d c16 %d e1p %d famtest %d", WLMAX, BWL, L, BUDGET, BUDGET2, DEPTH, MAXNODES, (int)HUB, HSLACK, HBUDGET, (int)REENTER, REDEPTH, TWL, (int)EXACTT, (int)SYMBFS, (int)SYMCONNECT, (int)DESCEND, MCAP, BFSCAP, (int)C16EXACT, (int)E1PRIME, FAMTEST_L); return string(b); };
  size_t NI0 = 0; double ELAPSED0 = 0; bool PARTIAL57 = false; size_t CKNODE57 = 0;
  auto ck_save = [&](size_t ni_next, double elapsed_total) {
    string tmp = CKPTFILE + ".tmp"; FILE* f = fopen(tmp.c_str(), "wb"); if (!f) { fprintf(stderr, "FATAL: cannot open %s\n", tmp.c_str()); exit(6); }
    CkOut o{f}; ckw(o, CKMAGIC); ckws(o, ckparams()); ckw(o, ni_next); ckw(o, elapsed_total);
    { size_t n = CL.size(); ckw(o, n); for (auto& K : CL) { ckwv(o, K.w); ckw(o, K.wl); size_t m = K.stabs.size(); ckw(o, m); for (auto& sg : K.stabs) ckwv(o, sg); ckw(o, K.torus); } }
    { size_t n = DCNAME.size(); ckw(o, n); for (auto& s : DCNAME) ckws(o, s); }
    { size_t n = NODES.size(); ckw(o, n); for (auto& z : NODES) { ckw(o, z.cls); ckwv(o, z.s); ckw(o, z.F); ckw(o, z.parent); ckw(o, z.depth); ckwv(o, z.via); ckw(o, z.kind); ckwv(o, z.dseq); ckwv(o, z.tseq); } }
    ckw_cmap(o, VIS); ckw_cmap(o, VISRAW); ckw_sset(o, nodekeys);
    { size_t n = TFAMKEY.size(); ckw(o, n); for (auto& kv : TFAMKEY) { ckws(o, kv.first); ckw(o, kv.second.first); ckw(o, kv.second.second); } }
    { size_t n = COMPS.size(); ckw(o, n); for (auto& z : COMPS) { ckw(o, z.node); ckw(o, z.cls); ckws(o, z.minw); ckw(o, z.size); ckw(o, z.full); } }
    ckwv(o, NODECOMP);
    { size_t n = ENDS.size(); ckw(o, n); for (auto& kv : ENDS) { ckws(o, kv.first); ckws(o, kv.second); } }
    { size_t n = HUBC.size(); ckw(o, n); for (auto& kv : HUBC) { ckw(o, kv.first); size_t m = kv.second.size(); ckw(o, m); for (auto& p : kv.second) { ckw(o, p.A); ckw(o, p.B); ckw(o, p.e); ckw(o, p.a); ckw(o, p.kind); ckwv(o, p.t); ckw(o, p.P); ckw(o, p.loc); } } }
    ckw_sset(o, hubdone); ckw_smap(o, hubClassesMet); ckw_smap(o, reTypes); ckw_smap(o, torusTypes); ckw_smap(o, escByH); ckw_smap(o, coincByG);
    ckw_imap(o, nodesbydepth); ckw_imap(o, nodesbykind); ckwv(o, GENS_FOUND);
    size_t loc[] = {nskipm, nbfs, nfull, nst, nTend[0], nTend[1], nTm, ncoinc, nesc, nshow, nskipcomp, nhubsep, nhubbfs, nhubnodes, nhubpart, nhubin, nhubout, nhubesc, nhubopen, nhubshow, nre, nrehub,
                    ntexcoinc, ntexskip, ntexspawnskip, ntexwords, ntexhubsep, ntexhubmem, ndumpseen, ndump, (size_t)nchains};
    for (size_t v : loc) ckw(o, v);
#define CKW1(v) ckw(o, v);
    CK_GLOBALS(CKW1)
#undef CKW1
    ckw(o, CKMAGIC); fflush(f); if (ferror(f)) { fprintf(stderr, "FATAL: checkpoint write error\n"); exit(6); } fclose(f);
    if (rename(tmp.c_str(), CKPTFILE.c_str()) != 0) { fprintf(stderr, "FATAL: rename %s\n", CKPTFILE.c_str()); exit(6); }
  };
  auto ck_load = [&]() {
    FILE* f = fopen(RESUMEFILE.c_str(), "rb"); if (!f) { fprintf(stderr, "FATAL: cannot open %s\n", RESUMEFILE.c_str()); exit(6); }
    CkIn r{f}; u64 mg; ckr(r, mg); if (mg != CKMAGIC) { fprintf(stderr, "FATAL: not a Round 57 checkpoint\n"); exit(6); }
    string pr; ckrs(r, pr); if (pr != ckparams()) { fprintf(stderr, "FATAL: checkpoint parameters differ:\n  saved:   %s\n  current: %s\n", pr.c_str(), ckparams().c_str()); exit(6); }
    ckr(r, NI0); ckr(r, ELAPSED0);
    { size_t n; ckr(r, n); CL.assign(n, Cls()); CLID.clear(); for (size_t i = 0; i < n; i++) { Cls& K = CL[i]; ckrv(r, K.w); ckr(r, K.wl); size_t m; ckr(r, m); K.stabs.assign(m, vector<int>()); for (auto& sg : K.stabs) ckrv(r, sg); ckr(r, K.torus); CLID[K.w] = (int)i; } }
    { size_t n; ckr(r, n); DCNAME.assign(n, string()); DCID.clear(); for (size_t i = 0; i < n; i++) { ckrs(r, DCNAME[i]); DCID[DCNAME[i]] = (int)i; } }
    { size_t n; ckr(r, n); NODES.assign(n, Node()); for (auto& z : NODES) { ckr(r, z.cls); ckrv(r, z.s); ckr(r, z.F); ckr(r, z.parent); ckr(r, z.depth); ckrv(r, z.via); ckr(r, z.kind); ckrv(r, z.dseq); ckrv(r, z.tseq); } }
    ckr_cmap(r, VIS); ckr_cmap(r, VISRAW); ckr_sset(r, nodekeys);
    { size_t n; ckr(r, n); TFAMKEY.clear(); for (size_t i = 0; i < n; i++) { string k; int c; M2 F; ckrs(r, k); ckr(r, c); ckr(r, F); TFAMKEY[k] = {c, F}; } }
    { size_t n; ckr(r, n); COMPS.assign(n, Comp()); for (auto& z : COMPS) { ckr(r, z.node); ckr(r, z.cls); ckrs(r, z.minw); ckr(r, z.size); ckr(r, z.full); } }
    ckrv(r, NODECOMP);
    { size_t n; ckr(r, n); ENDS.clear(); for (size_t i = 0; i < n; i++) { string k, v; ckrs(r, k); ckrs(r, v); ENDS[k] = v; } }
    { size_t n; ckr(r, n); HUBC.clear(); for (size_t i = 0; i < n; i++) { int k; size_t m; ckr(r, k); ckr(r, m); vector<HubP> v(m); for (auto& p : v) { ckr(r, p.A); ckr(r, p.B); ckr(r, p.e); ckr(r, p.a); ckr(r, p.kind); ckrv(r, p.t); ckr(r, p.P); ckr(r, p.loc); } HUBC[k] = v; } }
    ckr_sset(r, hubdone); ckr_smap(r, hubClassesMet); ckr_smap(r, reTypes); ckr_smap(r, torusTypes); ckr_smap(r, escByH); ckr_smap(r, coincByG);
    ckr_imap(r, nodesbydepth); ckr_imap(r, nodesbykind); ckrv(r, GENS_FOUND);
    size_t* loc[] = {&nskipm, &nbfs, &nfull, &nst, &nTend[0], &nTend[1], &nTm, &ncoinc, &nesc, &nshow, &nskipcomp, &nhubsep, &nhubbfs, &nhubnodes, &nhubpart, &nhubin, &nhubout, &nhubesc, &nhubopen, &nhubshow, &nre, &nrehub,
                     &ntexcoinc, &ntexskip, &ntexspawnskip, &ntexwords, &ntexhubsep, &ntexhubmem, &ndumpseen, &ndump};
    for (size_t* p : loc) ckr(r, *p);
    { size_t v; ckr(r, v); nchains = (int)v; }
#define CKR1(v) ckr(r, v);
    CK_GLOBALS(CKR1)
#undef CKR1
    ckr(r, mg); if (mg != CKMAGIC) { fprintf(stderr, "FATAL: checkpoint trailer missing\n"); exit(6); }
    fclose(f);
    printf("# Round 57: RESUMED from %s at node %zu of %zu (classes %zu, components %zu, recorded states %zu; %.1fs in earlier segments)\n", RESUMEFILE.c_str(), NI0, NODES.size(), CL.size(), COMPS.size(), VIS.size(), ELAPSED0);
    fflush(stdout);
  };
  if (!RESUMEFILE.empty()) ck_load();
  for (size_t ni = NI0; ni < NODES.size(); ni++) {
    bool stop57 = false;
    if (ni > NI0) {
      if (STOPAFTER > 0 && chrono::duration<double>(chrono::steady_clock::now() - t0).count() > STOPAFTER) stop57 = true;
      else if (((ni - NI0) & 255) == 0) {
        if (STOPMEM > 0 && ck_vm_mb() > STOPMEM) { stop57 = true; printf("# Round 57: address space %.0f MB > --stopmem %.0f MB\n", ck_vm_mb(), STOPMEM); }
        else if (!CKPTFILE.empty() && access((CKPTFILE + ".stop").c_str(), F_OK) == 0) { stop57 = true; printf("# Round 57: stop file %s.stop found\n", CKPTFILE.c_str()); }
      }
    }
    if (stop57) {
      double tot = ELAPSED0 + chrono::duration<double>(chrono::steady_clock::now() - t0).count();
      if (!CKPTFILE.empty()) ck_save(ni, tot);
      PARTIAL57 = true; CKNODE57 = ni;
      printf("# Round 57: CHECKPOINT at node %zu of %zu (%s; %.1fs in all segments); the data below are PARTIAL (NOT A CLOSURE yet)\n", ni, NODES.size(), CKPTFILE.empty() ? "no --ckpt file given" : CKPTFILE.c_str(), tot);
      fflush(stdout); break;
    }
    Node nd = NODES[ni]; nodesbydepth[nd.depth]++; nodesbykind[nd.kind]++;'''
sub(LOOP, SAVELOAD)

# 4. elapsed time over all segments, partial marker, exit code 7 for a partial segment
sub("  double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();\n  if (!DUMPCLS.empty())",
    "  double el = ELAPSED0 + chrono::duration<double>(chrono::steady_clock::now() - t0).count();   // Round 57: all segments\n"
    "  if (PARTIAL57) printf(\"# Round 57: PARTIAL segment: nodes processed %zu of %zu known (frontier %zu)\\n\", CKNODE57, NODES.size(), NODES.size() - CKNODE57);\n"
    "  if (!DUMPCLS.empty())")
# the last 'return 0;' of main
idx = out.rfind("  return 0;\n}")
if idx < 0 or out[idx:].count("return 0;") != 1:
    sys.exit("final return of main not found")
out = out[:idx] + "  if (PARTIAL57) { fflush(stdout); return 7; }   // Round 57: checkpointed segment\n" + out[idx:]
open(sys.argv[2], 'w').write(out)
print("patched", sys.argv[1], "->", sys.argv[2])
