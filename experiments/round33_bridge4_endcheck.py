#!/usr/bin/env python3
"""Round 33, track bridge4: independent re-check of T(2,P) end states of the open-end closure.

Input: "END W t F R" lines printed by round33_bridge4_open --dumpends (W frozen class word, t the T(2,P) word met
in Fam(W), F the frame of the state (t, W), R the hidden reflection R_U(t) computed by the C++ program, which
found R in D).  For every line this script
  (1) writes a zero-move "certificate" whose start state is (t, W) and runs Round 32's GAP verifier
      experiments/round32_mech2_reflverify.py on it: GAP checks psi o psi^-1 = id, psi(x^P y^2) ~ t^{+-1},
      rho(t) ~ t^{+-1} for rho = psi beta_P psi^-1, and computes the matrix M of rho (the local reflection);
  (2) computes R' = F M F^-1 in Python and checks R' = +-R and R' in D (D = closure of the reference matrices).
Usage: python3 round33_bridge4_endcheck.py ENDFILE "a,b,c,d;a,b,c,d;..." [max_lines]
Prints one line per end state and a summary "ENDCHECK n checked, n agree, n in D".
"""
import sys, json, subprocess, tempfile, os, re

VERIFIER = '/home/user/ac-conjecture-proof/experiments/round32_mech2_reflverify.py'

def mm(A, B):
    return [[A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
            [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]]

def minv(A):
    d = A[0][0]*A[1][1] - A[0][1]*A[1][0]
    assert d in (1, -1)
    return [[A[1][1]*d, -A[0][1]*d], [-A[1][0]*d, A[0][0]*d]]

def parse_m(s):
    a, b, c, d = (int(v) for v in s.split(','))
    return [[a, b], [c, d]]

def closure(gens):
    I = [[1, 0], [0, 1]]
    seen = {json.dumps(I)}; todo = [I]
    while todo:
        X = todo.pop()
        for g in gens:
            Y = mm(X, g); k = json.dumps(Y)
            if k not in seen:
                seen.add(k); todo.append(Y)
                if len(seen) > 1000:
                    raise ValueError('reference group not finite')
    return seen

def main():
    fn, refs = sys.argv[1], sys.argv[2]
    mx = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    D = closure([parse_m(r) for r in refs.split(';')])
    n = nagree = nin = 0
    for line in open(fn):
        if not line.startswith('END '):
            continue
        if n >= mx:
            break
        _, W, t, Fs, Rs = line.split()
        F, R = parse_m(Fs), parse_m(Rs)
        cert = {"start": [t, W], "generators": "xy", "moves": [], "target": [t, W], "stable": False,
                "automorphism": {"x": "x", "y": "y", "matrix": [[1, 0], [0, 1]]}}
        with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
            json.dump(cert, f); cfn = f.name
        out = subprocess.run([sys.executable, VERIFIER, cfn, '0', '0'], capture_output=True, text=True).stdout
        os.unlink(cfn)
        g = [l for l in out.splitlines() if l.strip().startswith('GAP:')]
        m = re.search(r'RESULT\s+(\w+)\s+(\w+)\s+(\w+)\s+(\[.*\])', g[0]) if g else None
        n += 1
        if not m or not (m.group(1) == m.group(2) == m.group(3) == 'true'):
            print('FAIL', W, t, 'verifier output:', out.strip().replace('\n', ' | ')[:300])
            continue
        M = json.loads(m.group(4).replace(' ', ''))
        Rp = mm(mm(F, M), minv(F))
        agree = Rp == R or Rp == [[-v for v in r] for r in R]
        ind = json.dumps(Rp) in D
        nagree += agree; nin += ind
        print('END', W, t, 'F', Fs, 'local', M, "R'", Rp, 'agree' if agree else 'DISAGREE', 'inD' if ind else 'NOT_IN_D')
    print(f'ENDCHECK {n} checked, {nagree} agree with the C++ value (up to sign), {nin} in D')

if __name__ == '__main__':
    main()
