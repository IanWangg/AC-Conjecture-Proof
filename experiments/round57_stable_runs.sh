#!/bin/bash
# Round 57 `stable` (research/round-57-stable.md): every command behind sections 2-6, as run.
#
#   bash experiments/round57_stable_runs.sh STEP S
#
#   S = absolute scratch directory (outputs).  S56 = Round 56's stable scratch (read only): an/ak3_s3_tw2.{lt,A5}
#   (AK3's 81,830 slack-3 tw-2 members and their A5 types), an/p7_tw2.{lt,A5}, an/e562_tw2_{all,s2}.{lt,fp},
#   down/E562v13_c16.ck (the E562v13 checkpoint), r107s.txt, ak3.txt.
#   STEP: build | profiles | lexc | lexcb3 | nexc | gen1 | e562pair | pair | r107 | r107an | gapcheck | profcheck |
#         e562seg3 | e562an | lean
# Every heavy job: nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time.
set -eu
STEP=$1
S=$2
E=$(cd "$(dirname "$0")" && pwd)
R=$(dirname "$E")
S56=/tmp/claude-0/s/481689775154/scratchpad/stable56
mkdir -p "$S/bin" "$S/an" "$S/down" "$S/src"
cd "$S"
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }
G="python3 -I -B $E/round56_stable_gamma.py"

if [ "$STEP" = build ]; then
  for b in "mm35 round35_stable_mm.cpp" "down55 round55_stable_down.cpp" "nbr56 round56_stable_nbr.cpp" \
           "comp57 round57_stable_comp.cpp"; do
    set -- $b
    g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/bin/$1" "$E/$2"
  done
  g++ -O2 -march=native -std=c++17 -o "$S/bin/epi56" "$E/round56_stable_epi.cpp"
  g++ -O2 -march=native -std=c++17 -o "$S/bin/cone57" "$E/round57_stable_cone.cpp"
  cp "$S56"/r107s.txt "$S56"/ak3.txt "$S/"
  cp "$S56"/down/e562_13.txt "$S/down/"
fi

if [ "$STEP" = profiles ]; then
  # Section 2: 72 representatives of the A5-types of AK3's slack-3 tw-2 stratum (12 per type, all of the smaller
  # types; seed 5701), their one-move exits, and the A5 cone profiles of the exits with tw 3, 4, 5
  cd an
  cp "$S56"/an/ak3_s3_tw2.lt "$S56"/an/ak3_s3_tw2.A5 .
  python3 -I - <<'PY'
import collections, random
lt=[l for l in open('ak3_s3_tw2.lt') if l.strip()]
ty=[l.split()[5] for l in open('ak3_s3_tw2.A5') if l.strip()]
by=collections.defaultdict(list)
for i,t in enumerate(ty): by[t].append(i)
random.seed(5701)
out=open('ak3_reps.lt','w'); info=open('ak3_reps.info','w')
for t in sorted(by, key=lambda s:int(s.split('=')[1])):
    rows=by[t]; pick=rows if len(rows)<=12 else sorted(random.sample(rows,12))
    for r in pick: out.write(lt[r]); info.write('%d %s\n'%(r+1,t))
PY
  lim "../bin/nbr56 ak3_reps.lt --twmax 30 > ak3_reps.nbr"
  awk '$3>=3' ak3_reps.nbr > ak3_reps_up.nbr
  awk '$3==3||$3==4||$3==5' ak3_reps_up.nbr | cut -d' ' -f3- > ak3_up345.lt
  lim "$G ak3_up345.lt --out ak3_up345.pres"
  lim "../bin/cone57 ak3_up345.pres A5 --profile 1 --maxnodes 200000000 > ak3_up345.cone"
fi

if [ "$STEP" = lexc ]; then
  # Section 3.1: L~-excursions: 120 of the 3,750 raised tw-4 exits (seed 5702), each tw-4 component explored to
  # 1,500 members with V <= 14, its one-move returns to tw <= 2, and their A5 types per component
  cd an
  awk '$3==4' ak3_reps_up.nbr | cut -d' ' -f3- | sort -u > ak3_up4.lt
  python3 -I -c "
import random
random.seed(5702)
L=open('ak3_up4.lt').readlines()
open('ak3_up4_s120.lt','w').writelines(random.sample(L,120))"
  lim "../bin/comp57 ak3_up4_s120.lt --cap 14 --maxmem 1500 > ak3_up4_s120.ret"
  grep '^R' ak3_up4_s120.ret | cut -d' ' -f5- | sort -u > s120_ret.lt
  lim "$G s120_ret.lt --out s120_ret.pres"
  lim "../bin/epi56 s120_ret.pres A5 --maxnodes 400000000 > s120_ret.A5"
  python3 -I -B "$E/round57_stable_exctab.py" ak3_up4_s120.ret s120_ret.lt s120_ret.A5
fi

if [ "$STEP" = lexcb3 ]; then
  # Section 3.1, control: the same for B^3's class (10 + 10 of P_7's tw-2 members with / without A5 quotient,
  # seed 5704; 60 of their raised tw-4 exits, seed 5705)
  cd an
  cp "$S56"/an/p7_tw2.lt "$S56"/an/p7_tw2.A5 .
  python3 -I -c "
import random
random.seed(5704)
lt=[l for l in open('p7_tw2.lt') if l.strip()]
a5=[l.split()[5] for l in open('p7_tw2.A5') if l.strip()]
yes=[l for l,t in zip(lt,a5) if t!='homs=256']; no=[l for l,t in zip(lt,a5) if t=='homs=256']
open('p7_s20.lt','w').writelines(random.sample(yes,10)+random.sample(no,10))"
  lim "../bin/nbr56 p7_s20.lt --twmax 30 --kinds L > p7_s20.nbr"
  awk '$3==4' p7_s20.nbr | cut -d' ' -f3- | sort -u > p7_up4.lt
  python3 -I -c "
import random
random.seed(5705)
L=open('p7_up4.lt').readlines()
open('p7_up4_s60.lt','w').writelines(random.sample(L,60))"
  lim "../bin/comp57 p7_up4_s60.lt --cap 14 --maxmem 1500 > p7_up4_s60.ret"
  grep '^R' p7_up4_s60.ret | awk '$5==2' | cut -d' ' -f5- | sort -u > p7_ret.lt
  lim "$G p7_ret.lt --out p7_ret.pres"
  lim "../bin/epi56 p7_ret.pres A5,L27 --maxnodes 400000000 > p7_ret.fp"
  grep '^R' p7_up4_s60.ret | awk '{print $4, $5}' | sort | uniq -c
  python3 -I -B "$E/round57_stable_exctab.py" p7_up4_s60.ret p7_ret.lt p7_ret.fp
fi

if [ "$STEP" = nexc ]; then
  # Section 3.2: N-excursions: the odd-tw exits of the 72 representatives (all 52 tw-3 exits, samples of 80 / 60 / 30
  # of the tw-5 / 7 / 9 exits, seed 5703), each component explored to 1,500 members with V <= 14, all returns
  cd an
  for t in 3 5 7 9; do awk -v t=$t '$3==t' ak3_reps_up.nbr | cut -d' ' -f3- | sort -u > ak3_up$t.lt; done
  python3 -I -c "
import random
random.seed(5703)
for t,n in [(3,52),(5,80),(7,60),(9,30)]:
    L=open('ak3_up%d.lt'%t).readlines()
    open('ak3_up%d_s.lt'%t,'w').writelines(random.sample(L,min(n,len(L))))"
  cat ak3_up3_s.lt ak3_up5_s.lt ak3_up7_s.lt ak3_up9_s.lt > ak3_upodd_s.lt
  # (as run, with --paths ak3_upodd_s.paths, 600 MB; the paths of the two new types were kept:
  #  results/round57_stable_newtype_paths.txt)
  lim "../bin/comp57 ak3_upodd_s.lt --cap 14 --maxmem 1500 > ak3_upodd_s.ret"
  grep '^R' ak3_upodd_s.ret | awk '{print $4, $5}' | sort | uniq -c
  grep '^R' ak3_upodd_s.ret | awk '$5<=2' | cut -d' ' -f5- | sort -u > odd_ret_cat.lt
  lim "$G odd_ret_cat.lt --out odd_ret_cat.pres"
  lim "../bin/epi56 odd_ret_cat.pres A5 --maxnodes 400000000 > odd_ret_cat.A5"
  python3 -I -B "$E/round57_stable_exctab.py" ak3_upodd_s.ret odd_ret_cat.lt odd_ret_cat.A5 --src ak3_reps_up.nbr ak3_reps.info ak3_upodd_s.lt
fi

if [ "$STEP" = gen1 ]; then
  # Section 3.3: second generation: 4 members of least V of each of the types (1456,8), (1216,6), (376,1), (616,3)
  # among the returns, their N / Ninv exits, components to 800 members with V <= 15
  cd an
  python3 -I - <<'PY'
import collections
lt=[l.strip() for l in open('odd_ret_cat.lt') if l.strip()]
A=[l.split() for l in open('odd_ret_cat.A5') if l.strip()]
by=collections.defaultdict(list)
for l,f in zip(lt,A): by[(f[5].split('=')[1],f[7].split('=')[1])].append(l)
out=open('gen1_reps.lt','w'); info=open('gen1_reps.info','w')
for t in [('1456','8'),('1216','6'),('376','1'),('616','3')]:
    for l in sorted(by[t], key=lambda l:int(l.split()[1]))[:4]: out.write(l+'\n'); info.write('%s/%s\n'%t)
PY
  lim "../bin/nbr56 gen1_reps.lt --twmax 30 --kinds N,Ninv > gen1_reps.nbr"
  awk '$3>=3' gen1_reps.nbr | cut -d' ' -f3- | sort -u > gen1_up.lt
  # As run: rows 1-76 in one job, rows 77-227 in a second, stopped there for time (the rows of gen1_up.lt are
  # sorted, so rows 1-227 are all 32 tw-3 starts, all 185 tw-5 starts and the first 10 of the 330 tw-7/tw-9 starts;
  # only rows with their 'S' line, i.e. complete rows, were kept).
  lim "../bin/comp57 gen1_up.lt --cap 15 --maxmem 800 --rows 1:227 > gen1_up.ret"
  grep '^R' gen1_up.ret | awk '$5<=2' | cut -d' ' -f5- | sort -u > gen1_ret.lt
  lim "$G gen1_ret.lt --out gen1_ret.pres"
  lim "../bin/epi56 gen1_ret.pres A5 --maxnodes 400000000 > gen1_ret.A5"
  python3 -I -B "$E/round57_stable_exctab.py" gen1_up.ret gen1_ret.lt gen1_ret.A5 --src gen1_reps.nbr gen1_reps.info gen1_up.lt
fi

if [ "$STEP" = e562pair ]; then
  # Section 4: N-excursions from three members each of E562's types I and II (components to 400 members, V <= 17)
  cd an
  cp "$S56"/an/e562_tw2_all.lt "$S56"/an/e562_tw2_all.fp "$S56"/an/e562_tw2_s2.lt "$S56"/an/e562_tw2_s2.fp .
  python3 -I - <<'PY'
import collections
def load(lt,fp):
    L=[l for l in open(lt) if l.strip()]; F=[l.split() for l in open(fp) if l.strip()]
    return [(l,(f[f.index('A5')+1],f[f.index('L27')+3])) for l,f in zip(L,F)]
d=load('e562_tw2_all.lt','e562_tw2_all.fp')+load('e562_tw2_s2.lt','e562_tw2_s2.fp')
by=collections.defaultdict(list)
for l,t in d: by[t].append(l)
out=open('e562_typereps.lt','w'); info=open('e562_typereps.info','w')
for t,ls in sorted(by.items(), key=lambda x:-len(x[1])):
    for l in ls[:3]: out.write(l); info.write('%s %s\n'%t)
PY
  $G e562_typereps.lt --out e562_typereps.pres
  lim "../bin/cone57 e562_typereps.pres A5,L27 --maxnodes 400000000 > e562_typereps.cone"
  head -6 e562_typereps.lt > e562_I_II.lt
  lim "../bin/nbr56 e562_I_II.lt --twmax 30 --kinds N,Ninv > e562_I_II.nbr"
  awk '$3>=3' e562_I_II.nbr | cut -d' ' -f3- | sort -u > e562_I_II_up.lt
  lim "../bin/comp57 e562_I_II_up.lt --cap 17 --maxmem 400 > e562_I_II_up.ret"
  grep '^R' e562_I_II_up.ret | awk '$5<=2' | cut -d' ' -f5- | sort -u > e562x_ret.lt
  lim "$G e562x_ret.lt --out e562x_ret.pres"
  lim "../bin/epi56 e562x_ret.pres A5,L27 --maxnodes 400000000 > e562x_ret.fp"
  # (as run: the first job was stopped after 10,100 presentations; the remaining 4,248 were typed by a second job on
  # the entries P 10101.. of e562x_ret.pres, written to e562x_rest.fp)
  python3 -I -B "$E/round57_stable_e562x.py" "$S/an"
fi

if [ "$STEP" = pair ]; then
  # Section 4: discovery order of the eight types in Round 56's dumps (run lengths), and the neighbour profiles and
  # common neighbours of the first nine type-I and nine type-II classes of segment 1
  cd an
  python3 -I - <<'PYPAIR'
import collections
def load(lt,fp):
    L=[l for l in open(lt) if l.strip()]; F=[l.split() for l in open(fp) if l.strip()]
    return [(l,(f[f.index('A5')+1],f[f.index('A5')+3],f[f.index('L27')+3])) for l,f in zip(L,F)]
name={('homs=616','epis/Aut=1','epis/Aut=0'):'I',('homs=736','epis/Aut=4','epis/Aut=1'):'II',
      ('homs=496','epis/Aut=1','epis/Aut=2'):'III',('homs=736','epis/Aut=4','epis/Aut=2'):'IV',
      ('homs=1216','epis/Aut=7','epis/Aut=2'):'V',('homs=496','epis/Aut=2','epis/Aut=4'):'VI',
      ('homs=1216','epis/Aut=8','epis/Aut=3'):'VII',('homs=376','epis/Aut=1','epis/Aut=3'):'VIII'}
for nm in ['e562_tw2_all','e562_tw2_s2']:
    rl=[]
    for l,t in load(nm+'.lt',nm+'.fp'):
        s=name[t]
        if rl and rl[-1][0]==s: rl[-1][1]+=1
        else: rl.append([s,1])
    print(nm,' '.join('%s%d'%(s,c) for s,c in rl))
PYPAIR
  head -18 e562_tw2_all.lt > p18.lt
  lim "../bin/nbr56 p18.lt --twmax 30 > p18.nbr"
  python3 -I - <<'PYNB'
import collections
nb=collections.defaultdict(dict); pr=collections.defaultdict(collections.Counter)
for l in open('p18.nbr'):
    f=l.split(); r=int(f[0]); nb[r][' '.join(f[2:])]=f[1]; pr[r][(f[1],f[2],f[3])]+=1
for k in range(1,10):
    print(k, k+9, len(nb[k]), len(nb[k+9]), 'common', len(set(nb[k])&set(nb[k+9])), 'same profile', pr[k]==pr[k+9])
PYNB
fi

if [ "$STEP" = r107 ]; then
  # Section 5: R107small at slack 3 (cap 13), Round 54's parameters, with a tw-2 dump (exhausted in one segment)
  cd down
  lim "$S/bin/down55 search $S/r107s.txt R107small 13 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --order Vtw --transient 1 --fpbits 27 --timelimit 5100 --ckpt $S/down/R107small_c13.ck --path $S/down/R107small_c13.path --dumptw 2 --dump $S/down/R107small_c13_tw2.lt" > r107.out 2> r107.err
fi

if [ "$STEP" = r107an ]; then
  # Section 5: A5 types and the one-move drop test of R107small's 65,957 tw-2 classes
  cd an
  cp ../down/R107small_c13_tw2.lt r107_tw2.lt
  lim "$G r107_tw2.lt --out r107_tw2.pres"
  lim "../bin/epi56 r107_tw2.pres A5 --maxnodes 400000000 > r107_tw2.A5"
  lim "../bin/nbr56 r107_tw2.lt --twmax 1 > r107_tw2_drop.nbr"; wc -l r107_tw2_drop.nbr
  awk '{print $3, $6, $8}' r107_tw2.A5 | sort | uniq -c
fi

if [ "$STEP" = profcheck ]; then
  # Section 2, second check: every raised tw-4 exit (L) has a pair of cone classes whose A5 count equals the A5 count
  # of the tw-2 representative it was raised from (Prop. 2.3); sources of the tw-3 exits (after gapcheck's cone57 run)
  cd an
  python3 -I - <<'PYPC'
import collections, itertools
info=[l.split() for l in open('ak3_reps.info')]
cnt={i+1:int([x for x in f if x.startswith('epis/Aut=')][0].split('=')[1]) for i,f in enumerate(l.split() for l in open('ak3_reps.cone'))}
sel=[f for f in (l.split() for l in open('ak3_reps.nbr')) if 3<=int(f[2])<=5]
ok=bad=0; tw3=collections.Counter()
for a,c in zip(sel,(l.split() for l in open('ak3_up345.cone'))):
    src=int(a[0]); tw=int(a[2])
    if tw==3: tw3[info[src-1][1]]+=1
    if tw!=4 or a[1]!='L': continue
    masks={int(k):int(v) for k,v in (t.split(':') for t in [x for x in c if x.startswith('masks=')][0][6:].split(','))}
    pairs=[sum(v for k,v in masks.items() if (k>>i)&1 and (k>>j)&1) for i,j in itertools.combinations(range(4),2)]
    ok+=cnt[src] in pairs; bad+=cnt[src] not in pairs
print('tw-4 L exits with a pair of the source count:', ok, 'without:', bad, ' tw-3 exits by source:', dict(tw3))
PYPC
fi

if [ "$STEP" = gapcheck ]; then
  # Section 5: second check of the A5 counts with GAP on Round 48's independent presentation of Gamma (one
  # representative per type: R107small's nine types, AK3's 1456/8, 1216/6, 376/1)
  mkdir -p gq; cd gq
  python3 -I - <<'PYGQ'
import gzip
an='../an/'
def ty(f):
    i=f.index('A5'); return f[i+1].split('=')[1]+'/'+f[i+3].split('=')[1]
reps=[]; seen=set()
for l,a in zip(open(an+'r107_tw2.lt'),open(an+'r107_tw2.A5')):
    t=ty(a.split())
    if t not in seen: seen.add(t); reps.append(('R107',t,l.strip()))
seen=set()
for l,a in zip(gzip.open(an+'odd_ret_cat.lt.gz','rt'),open(an+'odd_ret_cat.A5')):
    t=ty(a.split())
    if t in ('1456/8','1216/6','376/1') and t not in seen: seen.add(t); reps.append(('AK3',t,l.strip()))
open('reps.lt','w').write(''.join(r[2]+'\n' for r in reps))
open('reps.info','w').write(''.join('%s %s\n'%(r[0],r[1]) for r in reps))
PYGQ
  python3 -B "$E/round53_stable_pres.py" reps.lt reps.g
  sed -i 's/^Print("ROW \(.*\)$/Print("ROW \1\nQ2 := GQuotients(S, AlternatingGroup(5));; Print("GQ_A5 ", Length(Q2), "\\n");/' reps.g
  lim "timeout 900 gap -q -o 2g reps.g < /dev/null" > reps.out
  grep GQ_A5 reps.out | paste - reps.info
  # cone masks (A5 and PSL(2,7)) of the 72 AK3 representatives; the type 616/3 splits by PSL(2,7) (rows 7, 10, 13)
  $G ../an/ak3_reps.lt --out ../an/ak3_reps.pres
  lim "../bin/cone57 ../an/ak3_reps.pres A5,L27 --maxnodes 400000000 > ../an/ak3_reps.cone"
  sed -n '7p;10p;13p' ../an/ak3_reps.lt > ak3_616.lt
  python3 -B "$E/round53_stable_pres.py" ak3_616.lt ak3_616.g
  sed -i 's/^Print("ROW \(.*\)$/Print("ROW \1\nQ := GQuotients(S, PSL(2,7));; Print("GQ_L27 ", Length(Q), "\\n");\nQ2 := GQuotients(S, AlternatingGroup(5));; Print("GQ_A5 ", Length(Q2), "\\n");/' ak3_616.g
  lim "timeout 600 gap -q -o 2g ak3_616.g < /dev/null" > ak3_616.out
  grep GQ_ ak3_616.out
fi

if [ "$STEP" = e562seg3 ]; then
  # Section 5: E562v13 at slack 3, segment 3 (40 minutes), resumed from Round 56's checkpoint (copied, loaded, the
  # copy removed by hand after the "resumed" line appeared, to keep the scratch under 2 GB); new checkpoint
  # E562v13_c16_s3.ck
  cd down
  cp "$S56"/down/E562v13_c16.ck "$S/down/E562v13_c16_in.ck"
  lim "$S/bin/down55 search $S/down/e562_13.txt E562v13 16 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --order Vtw --transient 1 --fpbits 26 --timelimit 2400 --maxstates 14000000 --resume $S/down/E562v13_c16_in.ck --ckpt $S/down/E562v13_c16_s3.ck --path $S/down/E562v13_c16_s3.path --dumptw 2 --dump $S/down/E562v13_c16_tw2_s3.lt" > e562seg3.out 2> e562seg3.err
fi

if [ "$STEP" = e562an ]; then
  # Section 5: Gamma-types (A5, PSL(2,7)) and the drop test of the tw-2 classes of segment 3
  cd an
  cp ../down/E562v13_c16_tw2_s3.lt e562_tw2_s3.lt
  lim "$G e562_tw2_s3.lt --out e562_tw2_s3.pres"
  lim "../bin/epi56 e562_tw2_s3.pres A5,L27 --maxnodes 400000000 > e562_tw2_s3.fp"
  lim "../bin/nbr56 e562_tw2_s3.lt --twmax 1 > e562_tw2_s3_drop.nbr"; wc -l e562_tw2_s3_drop.nbr
  # the classes not in Round 56's two dumps, and the types of all
  cat "$S56"/an/e562_tw2_all.lt "$S56"/an/e562_tw2_s2.lt | sort -u > e562_old.lt
  python3 -I - <<'PYS3'
import collections
L=[l.strip() for l in open('e562_tw2_s3.lt') if l.strip()]
F=[l.split() for l in open('e562_tw2_s3.fp') if l.strip()]
old=set(l.strip() for l in open('e562_old.lt'))
name={('616','1','0'):'I',('736','4','1'):'II',('496','1','2'):'III',('736','4','2'):'IV',('1216','7','2'):'V',
      ('496','2','4'):'VI',('1216','8','3'):'VII',('376','1','3'):'VIII'}
allc=collections.Counter(); newc=collections.Counter()
for l,f in zip(L,F):
    i=f.index('A5'); j=f.index('L27')
    t=(f[i+1].split('=')[1],f[i+3].split('=')[1],f[j+3].split('=')[1]); nm=name.get(t,str(t))
    allc[nm]+=1
    if l not in old: newc[(nm,l.split()[1])]+=1
print('all by type',dict(allc)); print('new by (type,V)',dict(newc))
PYS3
fi

if [ "$STEP" = lean ]; then
  export PATH=$HOME/.elan/bin:$PATH
  cd "$R/lean"
  nice -n 5 lake env lean ACResearch/Round57/StableCone.lean
fi
