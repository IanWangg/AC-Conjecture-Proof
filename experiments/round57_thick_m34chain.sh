#!/bin/bash
# Round 57, track thick: the m = 34 chain as it was actually run (research/round-57-thick.md section 2).  The scratch
# scripts chain34.sh, chain34c.sh, chain34f.sh, chain34g.sh, chain34h.sh, chain34i.sh ran these steps in this order;
# the first dtest was stopped after 241 keys (95 keys/min under the load) and the order changed so that the quotient
# search for all CAND orbits came first (every D_FAIL orbit is CAND).  Time limits as given.
W=/tmp/claude-0/s/481689775154/scratchpad/thick57
E=/home/user/ac-conjecture-proof/experiments; C=/home/user/ac-conjecture-proof/certificates
B=$W/bin; P=$E
cd $W/m34
heavy() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

# enumeration (one segment, COMPLETE), filter, Tietze triviality
heavy $B/dm57 --dmenum 34 34 L34s1 --timelimit 4800 > L34s1.out 2> L34s1.err
awk -F'\t' 'NF==6' L34s1.dm.tsv | awk -F'\t' '!seen[$1"|"$5]++' > L34.dm.tsv; cp L34s1.dmorb.tsv L34.dmorb.tsv
heavy $B/dm57 --dmfilter L34.dm.tsv L34.dmorb.tsv > L34.filter 2> L34.filter.err          # 4,301 CAND, 2,439 PRE_D_OK
awk -F'\t' '$5=="CAND"{print $1}' L34.filter | sort > L34.cand.keys
python3 -I -B $P/round57_thick_triv.py --keys < <(grep -v '^#' L34.dmorb.tsv | cut -f1) > L34.triv   # 0 of 6,740
python3 -I -B $P/round57_thick_triv.py --dm L34.dm.tsv L34s3.list                                  # 0 of 10,999

# first dtest pass, stopped after 241 complete keys (d1 = first 241 dtest lines, first 771 list lines)
heavy timeout 2700 stdbuf -oL $B/dm57 --dtest --list L34.cand.list < L34.cand.keys > L34.cand.dtest   # stopped by hand
head -n 241 L34.cand.dtest > d1.dtest; head -n 771 L34.cand.list > d1.list; tail -n +242 L34.cand.keys > rest.keys
python3 -I -B $P/round57_thick_hotd2.py --fast < d1.list > d1.hot; python3 -I -B $P/round57_thick_hkorbit.py d1.dtest d1.hot d1.hkorb

# PSL(2,p) on all CAND orbits
awk '{print $1"\t34"}' L34.cand.keys > cand34.tsv
heavy timeout 1200 $B/pslq 13 7 --trace < cand34.tsv > cand34.p13                                      # 3,034
awk -F'\t' '$2 ~ /^NONE/ {print $1"\t34"}' cand34.p13 > cand34.n13
heavy timeout 900 $B/pslq 61 11 --trace --pmin 17 < cand34.n13 > cand34.p61                            # 612
awk -F'\t' '$2 ~ /^NONE/ {print $1"\t34"}' cand34.p61 > cand34.n61
heavy timeout 600 $B/pslq 113 7 --trace --pmin 67 < cand34.n61 > cand34.p113                           # 23 (259 of 655 keys reached)
cut -f1 cand34.n61 | sort -u > n61.sorted; grep -P '\tQUOT' cand34.p113 | cut -f1 | sort -u > p113cert.sorted
comm -23 n61.sorted p113cert.sorted > open.sorted                                                       # 632
python3 -I -B $E/round55_thick_collect.py L34.cand.keys $C/round57_thick_m34_pslq.json "..." cand34.p13 cand34.p61 cand34.p113
python3 -I -B $E/round48_thick_permcheck.py $C/round57_thick_m34_pslq.json                             # 3,669 / 3,669

# the open orbits: dtest, Criterion H_k, prim/tight, pslsearch, scan2, second pass 67 <= p <= 113
heavy timeout 600 stdbuf -oL $B/dm57 --dtest --list open.list < open.sorted > open.dtest              # 632 D_FAIL
python3 -I -B $P/round57_thick_hotd2.py --fast < open.list > open.hot
python3 -I -B $P/round57_thick_hkorbit.py open.dtest open.hot open.hkorb                               # 94 HK_CERT, 538 tight
awk -F'\t' '!/^#/ && $8!="HK_CERT"{print $1}' open.hkorb | sort -u > openrest.keys
heavy timeout 240 python3 -I -B $E/round54_thick_tight.py --prim --fast < openrest.keys > openrest.prim
awk -F'\t' '$2 ~ /PRIM/ {print $1}' openrest.prim > prim.keys; awk -F'\t' '$2 !~ /PRIM/ {print $1}' openrest.prim > tight.keys
heavy timeout 540 python3 -I -B -u $E/round54_thick_pslsearch.py 7,11,13,17,19,23 6 < tight.keys > tight.psl      # 293 / 329
heavy timeout 480 python3 -I -B $E/round56_thick_dmverify.py --cols 3,4 < <(grep -v '^#' L34.dm.tsv) > all.verify
heavy timeout 600 python3 -I -B -u $E/round54_thick_tight.py --scan2 5 1500 12 --fast < prim.keys > prim.scan
awk -F'\t' '$5=="PRE_D_OK"{print $1"\t34"}' L34.filter > pre34.tsv
heavy timeout 300 $B/pslq 13 7 --trace < pre34.tsv > pre34.p13
awk -F'\t' '$2 ~ /^NONE/ {print $1"\t34"}' pre34.p13 > pre34.n13
heavy timeout 300 $B/pslq 61 11 --trace --pmin 17 < pre34.n13 > pre34.p61
python3 -I -B $E/round55_thick_collect.py <(cut -f1 pre34.tsv) $C/round57_thick_m34_pre.json "..." pre34.p13 pre34.p61
python3 -I -B $E/round48_thick_permcheck.py $C/round57_thick_m34_pre.json
cat tight.psl prim.scan | grep -P '\tQUOT' | cut -f1 | sort -u > rest1.cert; sort -u openrest.keys | comm -23 - rest1.cert > rest2.keys
heavy timeout 300 $B/pslq 113 7 --trace --pmin 67 < <(awk '{print $1"\t34"}' rest2.keys) > rest2.p113
python3 -I -B $E/round55_thick_collect.py openrest.keys $C/round57_thick_m34_open.json "..." tight.psl prim.scan rest2.p113
python3 -I -B $E/round48_thick_permcheck.py $C/round57_thick_m34_open.json
# last attempts on the 47 still open (chain34j.sh): 0 + 0 + 14 + 10 certified, 23 open at the end
comm -23 rest2.keys <(grep -P '\tQUOT' rest2.p113 | cut -f1 | sort -u) > rest3.keys
heavy timeout 240 $B/pslq 199 7 --trace --pmin 114 < <(awk '{print $1"\t34"}' rest3.keys) > rest3.p199          # 0 / 47
grep -P '\tQUOT' rest3.p199 | cut -f1 | sort -u | comm -23 rest3.keys - > rest4.keys
heavy timeout 240 $B/pslq 307 7 --trace --pmin 200 < <(awk '{print $1"\t34"}' rest4.keys) > rest4.p307          # 0 (13 reached)
grep -P '\tQUOT' rest4.p307 | cut -f1 | sort -u | comm -23 rest4.keys - > rest5.keys
sort -u tight.keys | comm -12 rest5.keys - > rest5.tight; sort -u prim.keys | comm -12 rest5.keys - > rest5.prim
heavy timeout 300 python3 -I -B -u $E/round54_thick_pslsearch.py 29,31,37,41,43 6 < rest5.tight > rest5.tight.psl   # 14 / 36
heavy timeout 300 python3 -I -B -u $E/round54_thick_tight.py --scan2 5 1500 100 --fast < rest5.prim > rest5.prim.scan  # 10 / 11
python3 -I -B $E/round55_thick_collect.py openrest.keys $C/round57_thick_m34_open.json "..." tight.psl prim.scan rest2.p113 rest3.p199 rest4.p307 rest5.tight.psl rest5.prim.scan   # 515 / 538
python3 -I -B $E/round48_thick_permcheck.py $C/round57_thick_m34_open.json                                         # 515 / 515
grep '^OPEN' collect6.out | cut -f2 > final_open.keys                                                              # 23 -> results/round57_thick_m34_open.txt
cat d1.list open.list | python3 -I -B $E/round56_thick_dmverify.py > dl.verify                                    # DM 1,900 / 1,900
