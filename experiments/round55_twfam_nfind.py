"""Round 55 twfam: explicit elements of N3 = <<t2>> (normal closure in F(x, y)) whose image under rho5 or rho5phi is EXACTLY a
prescribed short element of Gbar5 = Z/5 * Z/2 (Round 54's beam search exact_elem, with a choice of beam and depth).
Used for the 'short relator atoms' of round55_twfam_build.py (option --mw1/--mw2 reads the words written here).
usage: python3 experiments/round55_twfam_nfind.py OUTFILE t2:X:Y:IX:IY:P' rho5|rho5phi BEAM DEPTH nf [nf ...]
       python3 experiments/round55_twfam_nfind.py OUTFILE t2:X:Y:IX:IY:P' rho5|rho5phi BEAM DEPTH --short NMAX MAXB
         (--short: up to NMAX elements whose images have 1..MAXB b's, any exponents; Round 54's short_elems)
  nf = a^k0 b a^k1 ... b a^kn written k0.k1.....kn (1 = a, 0.0 = b, 1.1.0 = abab, 2.2.0 = a^2ba^2b)
Each found element m is checked: m in N3 (beta(m) in the normal closure of the P'-relator, Lemma K style test of
round53_twfam_lib.in_normal) and image(m) == nf.  Output lines: M name nf |m| m"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, cred, inv, apply, image, in_normal
from round54_twfam_exact import exact_elem, short_elems
from round53_twfam_nsearch import cyc_form

if __name__ == '__main__':
    out, spec, name, beam, depth = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    t2, X, Y, IX, IY, Pp = spec.split(':'); Pp = int(Pp)
    f = open(out, 'a')
    if sys.argv[6] == '--short':
        t0 = time.time()
        for m in short_elems(t2, name, int(sys.argv[7]), maxb=int(sys.argv[8]), beam=beam, depth=depth):
            g = image(m, name)
            assert in_normal(cred(apply((X, Y), m)), Pp)
            nf = '.'.join(str(x) for x in g)
            print(f'# {t2} {name} short element with image {nf}: {len(m)} letters ({time.time() - t0:.0f}s)', flush=True)
            f.write(f'M {name} {nf} {len(m)} {m}\n'); f.flush()
        print(f'# done ({time.time() - t0:.0f}s)', flush=True)
        sys.exit(0)
    for nf in sys.argv[6:]:
        want = [int(x) for x in nf.split('.')]
        t0 = time.time()
        m = exact_elem(t2, name, want, beam, depth)
        if m is None:
            print(f'# {t2} {name} {nf}: none (beam {beam}, depth {depth}, {time.time() - t0:.0f}s)', flush=True); continue
        assert in_normal(cred(apply((X, Y), m)), Pp) and image(m, name) == [x % 5 for x in want]
        print(f'# {t2} {name} {nf}: {len(m)} letters ({time.time() - t0:.0f}s)', flush=True)
        f.write(f'M {name} {nf} {len(m)} {m}\n'); f.flush()
