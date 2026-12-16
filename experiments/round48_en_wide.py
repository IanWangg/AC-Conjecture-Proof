#!/usr/bin/env python3
"""Round 48, track en: wide word store for the Round 40 E(n) engine (research/round-48-en.md §2).
Input: the guarded engine written by round48_en_guard.py from experiments/round40_en_open.cpp.  Output: the same engine with a
256-bit key (unsigned _BitInt(256), clang++): 2 bits per letter for at most 120 letters, the length in bits 248-255, every
60-letter limit raised to 120, the exact torus enumeration allowed up to L = 116; the loud guards of round48_en_guard.py now fire
above 120 letters.  Every substitution is counted; the script fails if a pattern is missing.
Build: clang++ -O2 -march=native -std=c++17 -o open40w OUT.cpp
usage: python3 round48_en_wide.py round40_en_open_g48.cpp OUT.cpp"""
import sys
s = open(sys.argv[1]).read()
def rep(old, new, cnt):
    global s
    n = s.count(old)
    if n != cnt: sys.exit(f"{old[:60]!r}: {n} matches, expected {cnt}")
    s = s.replace(old, new)
rep("typedef __uint128_t K128;", "typedef unsigned _BitInt(256) K128;   // Round 48 wide build: <= 120 letters, length in bits 248-255", 1)
rep("if (w.size() > 60) { fflush(stdout); fprintf(stderr, \"FATAL (Round 48 guard): pack_w on a word of %zu letters (the 128-bit key holds 60)\\n\", w.size()); exit(5); }",
    "if (w.size() > 120) { fflush(stdout); fprintf(stderr, \"FATAL (Round 48 guard): pack_w on a word of %zu letters (the 256-bit key holds 120)\\n\", w.size()); exit(5); }", 1)
rep("k |= (K128)w.size() << 120; return k; }", "k |= (K128)w.size() << 248; return k; }", 1)
rep("static W unpack_w(K128 k) { int n = (int)(k >> 120);", "static W unpack_w(K128 k) { int n = (int)(k >> 248);", 1)
rep("struct KH128 { size_t operator()(const K128& k) const { u64 a = (u64)k, b = (u64)(k >> 64); u64 h = a * 0x9E3779B97F4A7C15ULL; h ^= b + 0x632BE59BD9B4E019ULL + (h << 6) + (h >> 2); return (size_t)(h ^ (h >> 31)); } };",
    "struct KH128 { size_t operator()(const K128& k) const { u64 a = (u64)k, b = (u64)(k >> 64), c = (u64)(k >> 128), d = (u64)(k >> 192); u64 h = a * 0x9E3779B97F4A7C15ULL; h ^= b + 0x632BE59BD9B4E019ULL + (h << 6) + (h >> 2); h ^= c * 0xC2B2AE3D27D4EB4FULL + (h << 6) + (h >> 2); h ^= d + 0x165667B19E3779F9ULL + (h << 6) + (h >> 2); return (size_t)(h ^ (h >> 31)); } };", 1)
rep("if (n > 60) { fflush(stdout); fprintf(stderr, \"FATAL (Round 48 guard): canon_pack_raw", "if (n > 120) { fflush(stdout); fprintf(stderr, \"FATAL (Round 48 guard): canon_pack_raw", 1)
rep("u8 iv[64]; for (int k = 0; k < n; k++) iv[k] = INV(t[n - 1 - k]);", "u8 iv[128]; for (int k = 0; k < n; k++) iv[k] = INV(t[n - 1 - k]);", 1)
rep("key |= (K128)l << (2 * k); } key |= (K128)n << 120;", "key |= (K128)l << (2 * k); } key |= (K128)n << 248;", 1)
rep("if (L > 60 || (int)ca.size() > 60 || w.size() > 60) return frozen_family(w, a, L, budget);", "if (L > 120 || (int)ca.size() > 120 || w.size() > 120) return frozen_family(w, a, L, budget);", 1)
rep("u8 rot[64];", "u8 rot[128];", 3)
rep("if ((int)ca.size() > 60 && L <= 60 && nw <= 60) {", "if ((int)ca.size() > 120 && L <= 120 && nw <= 120) {", 1)
rep("if (L > 60 || (int)ca.size() > 60 || nw > 60) { fprintf(stderr, \"frozen_family_sym: words longer than 60\\n\"); exit(3); }",
    "if (L > 120 || (int)ca.size() > 120 || nw > 120) { fprintf(stderr, \"frozen_family_sym: words longer than 120\\n\"); exit(3); }", 1)
rep("if (L > 60 || (int)ca.size() > 60 || (int)cb.size() > 60 || (int)w.size() > 60) { NCONNSYMFALLBACK++;", "if (L > 120 || (int)ca.size() > 120 || (int)cb.size() > 120 || (int)w.size() > 120) { NCONNSYMFALLBACK++;", 1)
rep("  if ((int)w.size() > 60) return s;\n  while ((int)s.size() > 60) {", "  if ((int)w.size() > 120) return s;\n  while ((int)s.size() > 120) {", 1)
rep("if (N.size() < 2 || L > 56) return false;", "if (N.size() < 2 || L > 116) return false;", 1)
rep("if (canon_cyc(s).size() <= 60) out.push_back(pack_w(canon_cyc(s)));", "if (canon_cyc(s).size() <= 120) out.push_back(pack_w(canon_cyc(s)));", 1)
rep("if (base + E <= 60) {", "if (base + E <= 120) {", 1)
rep("if (c0.size() <= 60) in.insert(pack_w(c0));", "if (c0.size() <= 120) in.insert(pack_w(c0));", 1)
open(sys.argv[2], 'w').write(s)
print("wide build written:", sys.argv[2])
