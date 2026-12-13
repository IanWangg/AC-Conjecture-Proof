"""compare a char-0 reduced Groebner basis (Singular output of round32_stable_ngchart) with a char-p one:
every char-0 element must have leading coefficient prime to p, coefficients p-integral, and its reduction
mod p (made monic) must be the char-p element with the same leading monomial; the two lists must have the same
length (then the reductions form the char-p reduced basis and the vdims agree)."""
import re, sys
from fractions import Fraction

def section(path, start_marker='TVALS', stop='BUBBLES'):
    L = open(path).read().splitlines()
    i = L.index(start_marker)
    j = L.index(stop)
    body = L[i + 1:j]
    # skip the t-value lines (end with ',' and contain only numbers) at the start of the G section
    polys = []
    started = False
    for ln in body:
        s = ln.strip().rstrip(',')
        if not started and re.fullmatch(r'-?\d+', s):
            continue
        started = True
        polys.append(s)
    return polys

def parse(poly):
    terms = re.findall(r'[+-]?[^+-]+', poly.replace(' ', ''))
    out = []
    for t in terms:
        sign = -1 if t.startswith('-') else 1
        t = t.lstrip('+-')
        coef = Fraction(1)
        mono = []
        for f in t.split('*'):
            if re.fullmatch(r'\d+(/\d+)?', f):
                coef *= Fraction(f)
            else:
                if '^' in f:
                    v, e = f.split('^'); mono += [v] * int(e)
                else:
                    mono.append(f)
        out.append((tuple(sorted(mono)), sign * coef))
    return out

def red(poly, p):
    lead_m, lead_c = poly[0]
    if lead_c.denominator % p == 0 or lead_c.numerator % p == 0:
        return None, 'leading coefficient not a unit mod p'
    inv = pow(lead_c.numerator * pow(lead_c.denominator, -1, p) % p, -1, p)
    d = {}
    for m, c in poly:
        if c.denominator % p == 0:
            return None, 'coefficient not p-integral'
        v = c.numerator * pow(c.denominator, -1, p) * inv % p
        if v:
            d[m] = (d.get(m, 0) + v) % p
    return (lead_m, {m: v for m, v in d.items() if v}), None

def main(f0, fp, p):
    p = int(p)
    G0 = [parse(x) for x in section(f0)]
    Gp = [parse(x) for x in section(fp)]
    Gp_by_lead = {}
    for g in Gp:
        lm = g[0][0]
        d = {}
        for m, c in g:
            d[m] = int(c.numerator * pow(c.denominator, -1, p)) % p
        Gp_by_lead[lm] = {m: v for m, v in d.items() if v}
    bad = 0
    for g in G0:
        r, err = red(g, p)
        if err:
            print('FAIL', err, g); bad += 1; continue
        lm, d = r
        if Gp_by_lead.get(lm) != d:
            print('FAIL mismatch at leading monomial', lm, d, Gp_by_lead.get(lm)); bad += 1
    print('char0 elements %d, char%d elements %d, mismatches %d -> %s' % (len(G0), p, len(Gp), bad,
          'REDUCTION OK' if bad == 0 and len(G0) == len(Gp) else 'NOT OK'))

if __name__ == '__main__':
    main(*sys.argv[1:4])
