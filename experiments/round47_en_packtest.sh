#!/bin/bash
# Round 47, track en (research/round-47-en.md, section 3.2): the "third torus family" is produced by a 128-bit packing overflow.
# Builds pack_w/unpack_w/canon_cyc verbatim from the Round 40 engine, applies unpack_w(pack_w(canon_cyc(s))) to the start words of
# the f1 re-entry nodes (x^5y^2, W2(n)) read from closure signature files, and Whitehead-reduces (u, x^5y^2) with Round 44's
# independent canonicaliser (experiments/round44_en_spawnconc.py); prints the free-product key size and chi of W2(n) and of u.
# usage: WD=<scratch dir> bash experiments/round47_en_packtest.sh SIGFILE:NODE [SIGFILE:NODE ...]
WD=${WD:?set WD}; EXP=/home/user/ac-conjecture-proof/experiments; SRC=$EXP/round40_en_open.cpp
mkdir -p $WD && cd $WD
{ echo '#include <bits/stdc++.h>'; echo 'using namespace std; typedef uint8_t u8; typedef vector<u8> W;'
  grep -E '^static inline u8 INV|^static const char LC|^static string w2s|^static W s2w' $SRC
  sed -n '/^static size_t least_rot/,/^static W canon_cyc/p' $SRC
  sed -n '/^typedef __uint128_t K128/,/^static W unpack_w/p' $SRC
  echo 'int main() { string s; while (cin >> s) { W c = canon_cyc(s2w(s)); W u = unpack_w(pack_w(c)); printf("%zu %zu %s\n", c.size(), u.size(), w2s(u).c_str()); } }'
} > packtest.cpp
g++ -O2 -march=native -std=c++17 -o packtest packtest.cpp || exit 1
for a in "$@"; do f=${a%:*}; k=${a##*:}; awk -v k=$k '$1=="N" && $2==k {print $8}' $f; done > words.txt
./packtest < words.txt > unpacked.txt
python3 -B - << 'PY'
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round44_en_spawnconc as S
def nf_len(w, P=5, Q=2):
    img = {'x': ('a', 1), 'X': ('a', -1), 'y': ('b', 1), 'Y': ('b', -1)}
    st = []
    for c in w:
        g, e = img[c]; m = P if g == 'a' else Q
        if st and st[-1][0] == g:
            e2 = (st[-1][1] + e) % m; st.pop()
            if e2: st.append((g, e2))
        else:
            e %= m
            if e: st.append((g, e))
    while len(st) > 1 and st[0][0] == st[-1][0]:
        g = st[0][0]; m = P if g == 'a' else Q
        e = (st[0][1] + st[-1][1]) % m; st.pop(); st.pop(0)
        if e: st.insert(0, (g, e))
    return len(st)
chi = lambda w: 2 * (w.count('x') - w.count('X')) - 5 * (w.count('y') - w.count('Y'))
for w, line in zip(open('words.txt').read().split(), open('unpacked.txt')):
    a, b, u = line.split()
    r, img = S.reduce_pair(S.cred(u), 'xxxxxyy')
    lev, tor = S.level(r, img)
    print('W2: %d letters, key %d syllables, chi %d | unpacked u: %d letters, key %d syllables, chi %d | Whitehead-minimal (u, x5y2): '
          '%d, %d letters; level pairs %s' % (len(w), nf_len(w), chi(w), len(u), nf_len(u), chi(u), len(r), len(img), sorted(lev)[:2]))
PY
