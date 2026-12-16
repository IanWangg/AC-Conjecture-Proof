#!/usr/bin/env python3
"""Round 48, track en: guarded builds of the eleven closure engines of Rounds 36-43 (packing audit, research/round-48-en.md §1).

The engines pack cyclic words into a 128-bit key (2 bits per letter, length in bits 120-127), exact for at most 60 letters.
This script writes a patched copy of an engine with
  (G1) loud guards: pack_w, canon_pack_raw and canon_fast abort (exit 5, message on stderr) on a word of more than 60 letters,
       so that no remaining call site can truncate silently;
  (F1) the fix of the overflow in torus_exact_family: a start word of more than 60 letters is not packed; the caller processes
       it as an unpacked word, first, exactly as the start word of a family is meant to be processed (Round 36 design: "plus the
       start word itself"); Round 47's fix dropped it instead;
  (F2) the de-duplication key of the --descend branch (Round 39 and the Round 40 en engine) is not formed for start words of
       more than 60 letters (as in the Round 40 exact engine and later).
Every substitution is checked (exact number of matches) and the script fails if an expected pattern is missing.
usage: python3 round48_en_guard.py ENGINE.cpp OUT.cpp
"""
import sys, re
src = open(sys.argv[1]).read()
out = src
def sub(pat, rep, count_expected, flags=0, literal=True, optional=False):
    global out
    if literal:
        n = out.count(pat)
        if n != count_expected and not (optional and n == 0):
            sys.exit(f"pattern {pat[:70]!r}: {n} matches, expected {count_expected}")
        out = out.replace(pat, rep)
        return n
    else:
        new, n = re.subn(pat, rep, out, flags=flags)
        if n != count_expected and not (optional and n == 0):
            sys.exit(f"regex {pat[:70]!r}: {n} matches, expected {count_expected}")
        out = new
        return n
# (G1) loud guards
sub("static K128 pack_w(const W& w) { K128 k = 0;",
    "static K128 pack_w(const W& w) { if (w.size() > 60) { fflush(stdout); fprintf(stderr, \"FATAL (Round 48 guard): pack_w on a word of %zu letters (the 128-bit key holds 60)\\n\", w.size()); exit(5); } K128 k = 0;", 1)
sub("static inline K128 canon_pack_raw(const u8* t, int n, u8* rot) {",
    "static inline K128 canon_pack_raw(const u8* t, int n, u8* rot) {\n  if (n > 60) { fflush(stdout); fprintf(stderr, \"FATAL (Round 48 guard): canon_pack_raw on a word of %d letters\\n\", n); exit(5); }", 1, optional=True)
sub("static inline K128 canon_fast(const u8* t, int n) {",
    "static inline K128 canon_fast(const u8* t, int n) {\n  if (n > 60) { fflush(stdout); fprintf(stderr, \"FATAL (Round 48 guard): canon_fast on a word of %d letters\\n\", n); exit(5); }", 1, optional=True)
# (F1) torus_exact_family: the start word
sub("static bool torus_exact_family(int P, int Q, const W& s0, int L, vector<K128>& out) {",
    "static size_t NTEXLONG48 = 0; static bool TEXLONG_LAST = false;   // Round 48: start words > 60 letters (kept unpacked by the caller)\n"
    "static bool torus_exact_family(int P, int Q, const W& s0, int L, vector<K128>& out) {\n  TEXLONG_LAST = false;", 1)
sub("  out.push_back(pack_w(canon_cyc(s)));\n",
    "  if (canon_cyc(s).size() <= 60) out.push_back(pack_w(canon_cyc(s))); else { TEXLONG_LAST = true; NTEXLONG48++; }   // Round 48 fix\n", 1)
sub("  K128 k0 = pack_w(canon_cyc(s)); auto it0 = find(out.begin(), out.end(), k0); if (it0 != out.end()) iter_swap(out.begin(), it0);",
    "  if (!TEXLONG_LAST) { K128 k0 = pack_w(canon_cyc(s)); auto it0 = find(out.begin(), out.end(), k0); if (it0 != out.end()) iter_swap(out.begin(), it0); }", 1)
# caller in the closure loop
sub(r"(\n    vector<W> fam; vector<K128> exf;)", lambda m: m.group(1) + " bool exlong48 = false;", 1, literal=False)
INS = ('      exlong48 = TEXLONG_LAST; if (exlong48) { fam.clear(); fam.push_back(canon_cyc(nd.s)); for (auto& k : exf) fam.push_back(unpack_w(k)); '
       'printf("# Round 48: exact torus family start word of %zu letters processed unpacked\\n", nd.s.size()); }\n')
sub(r"(\n      if \(!torus_exact_family\(TPx, TQx, nd\.s, L, exf\)\)[^\n]*\n)", lambda m: m.group(1) + INS, 1, literal=False)
sub(r"(\n      string mw; for \(auto& k : exf\) \{[^\n]*\})\n", lambda m: m.group(1) + " if (exlong48 && mw.empty()) mw = w2s(canon_cyc(nd.s));\n", 1, literal=False)
sub("const size_t famsz = exactnode ? exf.size() : fam.size();",
    "const size_t famsz = exactnode ? (exlong48 ? fam.size() : exf.size()) : fam.size();", 1)
sub("const W s1 = exactnode ? unpack_w(exf[q]) : fam[q];",
    "const W s1 = exactnode ? (exlong48 ? fam[q] : unpack_w(exf[q])) : fam[q];", 1)
sub('  printf("# torus tests stopped at the level cap (non-torus): %zu\\n", NTORUSCAP);',
    '  printf("# torus tests stopped at the level cap (non-torus): %zu\\n", NTORUSCAP);\n  printf("# Round 48 guard: exact torus family start words longer than 60 letters (processed unpacked): %zu\\n", NTEXLONG48);', 1)
# (F2) --descend de-duplication key
sub("fam.push_back(c0); in.insert(pack_w(c0));", "fam.push_back(c0); if (c0.size() <= 60) in.insert(pack_w(c0));   // Round 48 fix", 1, optional=True)
open(sys.argv[2], 'w').write(out)
print("patched", sys.argv[1], "->", sys.argv[2])
