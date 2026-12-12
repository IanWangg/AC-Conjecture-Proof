#!/usr/bin/env python3
"""Round 24 (literature track): strict replay verifier for ordinary and stable AC paths.

Implementation A (integer words, stack free reduction).  Standard library only.

Words are lists of nonzero integers: generator i is i, its inverse is -i (1-based).
A state is (number_of_generators, [relator_1, ..., relator_k]); every relator is
kept freely reduced (never cyclically reduced: a cyclic permutation must be an
explicit conjugation).  Allowed elementary moves, all acting on ONE relator:

  invert(i)            r_i <- r_i^{-1}
  mul(i, j, e, side)   r_i <- r_i r_j^e (side 'R') or r_j^e r_i (side 'L'), i != j, e = +-1
  conj(i, g)           r_i <- g r_i g^{-1}, g a single letter (+-generator)
  stabilize()          add generator n+1 and relator [n+1]   (stable move AC4)
  destabilize(i)       relator r_i == [g] with g = +-generator, |g| does not occur in
                       any other relator, and |g| == n (the newest generator); delete
                       both (stable move AC5).  Requiring |g| == n avoids silent
                       renumbering; a renumbering is never applied implicitly.

Derived moves that are accepted only through their explicit expansion:
  conjw(i, w)          r_i <- w r_i w^{-1}, expanded into single-letter conj moves.

The verifier performs NO implicit normalization, swap, automorphism, quotient
rewriting, or cyclic reduction.  End states are compared exactly.

Input formats:
  * Lisitsa (Zenodo 10.5281/zenodo.14567743) text files: lines 'r1,r2 -> MOVE';
    MOVE in {INV, MULT-L, MULT-R, CONJ wXw', h1..h12}; the recorded state of every
    line is checked against the replayed state.
  * Shehper et al. h-sequences (arXiv:2408.15332, Section 3.5 / Appendix F).
  * JSON certificates: {"generators": n, "start": [[...],...], "end": [[...],...],
    "moves": [{"op": ...}, ...]}.

Usage:
  python3 round24_literature_verify.py --selftest
  python3 round24_literature_verify.py --lisitsa FILE [--expect-end 'aaaBBBB,abaBAB']
  python3 round24_literature_verify.py --shehper
  python3 round24_literature_verify.py --json CERT.json
"""
import argparse
import hashlib
import json
import sys

LETTER = {'a': 1, 'A': -1, 'b': 2, 'B': -2, 'x': 1, 'X': -1, 'y': 2, 'Y': -2}


class VerifyError(Exception):
    pass


def reduce_word(w):
    out = []
    for a in w:
        if not isinstance(a, int) or a == 0:
            raise VerifyError('bad letter %r' % (a,))
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out


def inverse(w):
    return [-a for a in reversed(w)]


def is_reduced(w):
    return all(w[k] != -w[k + 1] for k in range(len(w) - 1))


def parse_ab(s):
    """Parse a word over a,A,b,B (or x,X,y,Y); the empty word may be '' or '1'."""
    s = s.strip()
    if s in ('', '1', 'e'):
        return []
    try:
        return [LETTER[c] for c in s]
    except KeyError as exc:
        raise VerifyError('bad character %r in %r' % (exc.args[0], s))


def show(w):
    inv = {1: 'a', -1: 'A', 2: 'b', -2: 'B'}
    if all(abs(a) <= 2 for a in w):
        return ''.join(inv[a] for a in w) or '1'
    return ' '.join(str(a) for a in w) or '1'


class State:
    def __init__(self, ngens, rels):
        self.n = ngens
        self.rels = [list(r) for r in rels]
        for r in self.rels:
            self._check_word(r)
            if not is_reduced(r):
                raise VerifyError('start relator not freely reduced: %s' % show(r))

    def _check_word(self, w):
        for a in w:
            if not isinstance(a, int) or a == 0 or abs(a) > self.n:
                raise VerifyError('letter %r out of range for %d generators' % (a, self.n))

    def _idx(self, i):
        if not isinstance(i, int) or not (0 <= i < len(self.rels)):
            raise VerifyError('relator index %r out of range' % (i,))
        return i

    def invert(self, i):
        i = self._idx(i)
        self.rels[i] = inverse(self.rels[i])

    def mul(self, i, j, e=1, side='R'):
        i, j = self._idx(i), self._idx(j)
        if i == j:
            raise VerifyError('multiplication of a relator by itself is not an AC move')
        if e not in (1, -1) or side not in ('R', 'L'):
            raise VerifyError('bad multiplication parameters')
        other = self.rels[j] if e == 1 else inverse(self.rels[j])
        if side == 'R':
            self.rels[i] = reduce_word(self.rels[i] + other)
        else:
            self.rels[i] = reduce_word(other + self.rels[i])

    def conj(self, i, g):
        i = self._idx(i)
        self._check_word([g])
        self.rels[i] = reduce_word([g] + self.rels[i] + [-g])

    def conjw(self, i, w):
        """Conjugation by an arbitrary word, expanded into single-letter conjugations:
        w r w^{-1} = g_1 ( g_2 ( ... (g_m r g_m^{-1}) ... ) g_2^{-1}) g_1^{-1}."""
        self._check_word(w)
        for g in reversed(w):
            self.conj(i, g)

    def stabilize(self):
        self.n += 1
        self.rels.append([self.n])

    def destabilize(self, i):
        i = self._idx(i)
        r = self.rels[i]
        if len(r) != 1:
            raise VerifyError('destabilize: relator %d is not a single letter' % i)
        g = abs(r[0])
        if g != self.n:
            raise VerifyError('destabilize: only the newest generator may be removed (no renumbering)')
        for k, s in enumerate(self.rels):
            if k != i and any(abs(a) == g for a in s):
                raise VerifyError('destabilize: generator %d occurs in relator %d' % (g, k))
        del self.rels[i]
        self.n -= 1

    def snapshot(self):
        return (self.n, tuple(tuple(r) for r in self.rels))

    def total_length(self):
        return sum(len(r) for r in self.rels)


def apply_json_move(st, mv):
    op = mv.get('op')
    if op == 'invert':
        st.invert(mv['i'])
    elif op == 'mul':
        st.mul(mv['i'], mv['j'], mv.get('e', 1), mv.get('side', 'R'))
    elif op == 'conj':
        st.conj(mv['i'], mv['g'])
    elif op == 'conjw':
        st.conjw(mv['i'], mv['w'])
    elif op == 'stabilize':
        st.stabilize()
    elif op == 'destabilize':
        st.destabilize(mv['i'])
    else:
        raise VerifyError('unknown move %r' % (op,))


def replay_json(cert):
    st = State(cert['generators'], cert['start'])
    peak = st.total_length()
    max_rank = st.n
    for k, mv in enumerate(cert['moves']):
        try:
            apply_json_move(st, mv)
        except VerifyError as exc:
            raise VerifyError('move %d (%r): %s' % (k, mv, exc))
        peak = max(peak, st.total_length())
        max_rank = max(max_rank, st.n)
    end = (cert.get('end_generators', st.n), tuple(tuple(r) for r in cert['end']))
    if st.snapshot() != end:
        raise VerifyError('end state mismatch: got %r expected %r' % (st.snapshot(), end))
    return {'moves': len(cert['moves']), 'peak_total_length': peak, 'max_rank': max_rank,
            'end': st.snapshot()}


# ---- Shehper et al. h-moves (two generators a=x=1, b=y=2; relators r1=index 0, r2=index 1)
def apply_h(st, h):
    a, b = 1, 2
    table = {
        1: lambda: st.mul(1, 0, 1, 'R'),     # r2 -> r2 r1
        2: lambda: st.mul(0, 1, -1, 'R'),    # r1 -> r1 r2^-1
        3: lambda: st.mul(1, 0, -1, 'R'),    # r2 -> r2 r1^-1
        4: lambda: st.mul(0, 1, 1, 'R'),     # r1 -> r1 r2
        5: lambda: st.conj(1, -a),           # r2 -> a^-1 r2 a
        6: lambda: st.conj(0, -b),           # r1 -> b^-1 r1 b
        7: lambda: st.conj(1, -b),           # r2 -> b^-1 r2 b
        8: lambda: st.conj(0, a),            # r1 -> a r1 a^-1
        9: lambda: st.conj(1, a),            # r2 -> a r2 a^-1
        10: lambda: st.conj(0, b),           # r1 -> b r1 b^-1
        11: lambda: st.conj(1, b),           # r2 -> b r2 b^-1
        12: lambda: st.conj(0, -a),          # r1 -> a^-1 r1 a
    }
    if h not in table:
        raise VerifyError('unknown h-move %r' % (h,))
    table[h]()


def apply_lisitsa(st, move):
    move = move.strip()
    if move == 'INV':
        st.invert(0)
    elif move == 'INV-R':
        st.invert(1)
    elif move == 'MULT-L':
        st.mul(0, 1, 1, 'R')          # R(x,y) -> R(x*y, y)
    elif move == 'MULT-R':
        st.mul(1, 0, 1, 'R')          # R(x,y) -> R(x, y*x)
    elif move.startswith('CONJ-R '):
        st.conjw(1, _conj_word(move[len('CONJ-R '):]))
    elif move.startswith('CONJ '):
        st.conjw(0, _conj_word(move[len('CONJ '):]))
    elif move.startswith('h') and move[1:].isdigit():
        apply_h(st, int(move[1:]))
    else:
        raise VerifyError('unsupported Lisitsa move %r (automorphism moves are not AC moves)' % move)


def _conj_candidates(pattern):
    """Return the candidate conjugators of a pattern 'wXw2'.  Normally w2 = w^-1 and
    there is one candidate.  If the pattern is internally inconsistent (a typo in the
    source file), return both w and w2^-1; the caller keeps only a candidate that
    reproduces the recorded next state, and reports the typo."""
    pattern = pattern.strip()
    if pattern.count('X') == 0 and pattern.count('x') == 1:
        pattern = pattern.replace('x', 'X')
    if pattern.count('X') != 1:
        raise VerifyError('bad conjugation pattern %r' % pattern)
    left, right = pattern.split('X')
    w, w2 = parse_ab(left), parse_ab(right)
    if reduce_word(w + w2) == []:
        return [w], False
    return [w, inverse(w2)], True


def _conj_word(pattern):
    pattern = pattern.strip()
    # The placeholder for the relator is 'X'.  Two lines of Lisitsa's Zenodo files
    # (S1 line 26, S2 line 17) write it as lowercase 'x'; since the generators are
    # a, b this is unambiguous, and the recorded next state is checked anyway.
    if pattern.count('X') == 0 and pattern.count('x') == 1:
        pattern = pattern.replace('x', 'X')
    if pattern.count('X') != 1:
        raise VerifyError('bad conjugation pattern %r' % pattern)
    left, right = pattern.split('X')
    w, w2 = parse_ab(left), parse_ab(right)
    if reduce_word(w + w2) != []:
        raise VerifyError('conjugation pattern %r is not of the form w X w^-1' % pattern)
    return w


def parse_lisitsa(path):
    states, moves = [], []
    for line in open(path, encoding='utf-8', errors='replace'):
        line = line.strip()
        if not line or ',' not in line:
            continue
        head = line.split('->')[0].strip()
        # Lisitsa's files annotate two lines with a trailing '??'; drop annotations
        # (anything after the first whitespace-separated token) and a leading 'NN.'.
        head = head.split('.', 1)[-1].strip() if head[:1].isdigit() else head
        if not head:
            continue
        head = head.split()[0]
        if not all(c in 'aAbB,' for c in head):
            continue
        parts = head.split(',')
        if len(parts) != 2:
            continue
        r1, r2 = parts[0].strip(), parts[1].strip()
        if not r1 or not r2 or not all(c in 'aAbB' for c in r1 + r2):
            continue
        states.append((parse_ab(r1), parse_ab(r2)))
        moves.append(line.split('->')[1].strip() if '->' in line else None)
    return states, moves


def replay_lisitsa(path, expect_end=None):
    states, moves = parse_lisitsa(path)
    if len(states) < 2:
        raise VerifyError('no sequence found in %s' % path)
    st = State(2, states[0])
    peak = st.total_length()
    nmoves = 0
    typos = []
    for k in range(len(states) - 1):
        if moves[k] is None:
            raise VerifyError('line %d has no move' % k)
        mv = moves[k].strip()
        target = (2, tuple(tuple(r) for r in states[k + 1]))
        if mv.startswith('CONJ'):
            slot = 1 if mv.startswith('CONJ-R ') else 0
            cands, inconsistent = _conj_candidates(mv.split(None, 1)[1])
            if inconsistent:
                hits = []
                for w in cands:
                    trial = State(2, st.rels)
                    trial.conjw(slot, w)
                    if trial.snapshot() == target:
                        hits.append(w)
                if len(hits) != 1:
                    raise VerifyError('inconsistent conjugation pattern %r at move %d is not resolved by the recorded state' % (mv, k + 1))
                typos.append({'move': k + 1, 'pattern': mv, 'conjugator_used': show(hits[0])})
                st.conjw(slot, hits[0])
            else:
                st.conjw(slot, cands[0])
        else:
            apply_lisitsa(st, mv)
        nmoves += 1
        peak = max(peak, st.total_length())
        if st.snapshot() != (2, tuple(tuple(r) for r in states[k + 1])):
            raise VerifyError('after move %d (%s) got %s,%s but file records %s,%s' % (
                k + 1, moves[k], show(st.rels[0]), show(st.rels[1]),
                show(states[k + 1][0]), show(states[k + 1][1])))
    if moves[-1] is not None:
        raise VerifyError('last line carries a move but no end state')
    if expect_end is not None:
        e = [parse_ab(s) for s in expect_end.split(',')]
        if st.snapshot() != (2, tuple(tuple(r) for r in e)):
            raise VerifyError('end %s,%s differs from expected %s' % (show(st.rels[0]), show(st.rels[1]), expect_end))
    return {'file': path.split('/')[-1], 'moves': nmoves, 'peak_total_length': peak,
            'start': ','.join(show(r) for r in states[0]), 'end': ','.join(show(r) for r in st.rels),
            'source_typos_resolved_by_recorded_state': typos}


SHEHPER_P = ('ABaBAbaBBabAb', 'BAbbABabaBBa')   # x^-1 y^-1 x y^-1 x^-1 y x y^-2 x y x^-1 y, y^-1 x^-1 y^2 x^-1 y^-1 x y x y^-2 x
SHEHPER_H = [9, 7, 4, 8, 11, 5, 11, 9, 3, 10, 12, 7, 7, 9, 11, 5, 3, 5,
             4, 3, 12, 5, 7, 7, 1, 9, 11, 8, 3, 5, 10, 2, 6, 12, 9, 7,
             5, 11, 10, 3, 8, 11, 9, 2, 10, 12, 5, 7, 9, 11, 1, 9, 8]
AK3 = ('aaaBBBB', 'abaBAB')


def replay_shehper():
    st = State(2, [parse_ab(s) for s in SHEHPER_P])
    trace = [(show(st.rels[0]), show(st.rels[1]))]
    peak = st.total_length()
    for h in SHEHPER_H:
        apply_h(st, h)
        trace.append((show(st.rels[0]), show(st.rels[1])))
        peak = max(peak, st.total_length())
    return {'moves': len(SHEHPER_H), 'peak_total_length': peak,
            'start': ','.join(SHEHPER_P), 'end': ','.join(show(r) for r in st.rels),
            'end_is_AK3_exactly': tuple(show(r) for r in st.rels) == AK3, 'trace': trace}


def selftest():
    ok = 0
    # free reduction
    assert reduce_word([1, 2, -2, -1, 1]) == [1]; ok += 1
    # stable toy path: <x | x> -> stabilize -> <x,z | x, z> -> destabilize -> <x | x>
    cert = {'generators': 1, 'start': [[1]], 'end': [[1]],
            'moves': [{'op': 'stabilize'}, {'op': 'mul', 'i': 0, 'j': 1, 'e': 1, 'side': 'R'},
                      {'op': 'mul', 'i': 0, 'j': 1, 'e': -1, 'side': 'R'}, {'op': 'destabilize', 'i': 1}]}
    replay_json(cert); ok += 1
    # stable trivialization of <x,y | x y x^-1 y^-2 ... > style control: (x y, y) -> (x, y)
    cert2 = {'generators': 2, 'start': [[1, 2], [2]], 'end': [[1], [2]],
             'moves': [{'op': 'mul', 'i': 0, 'j': 1, 'e': -1, 'side': 'R'}]}
    replay_json(cert2); ok += 1
    # destabilization of a generator still in use must fail
    bad = {'generators': 1, 'start': [[1]], 'end': [[1]],
           'moves': [{'op': 'stabilize'}, {'op': 'mul', 'i': 1, 'j': 0, 'e': 1, 'side': 'R'},
                     {'op': 'destabilize', 'i': 1}]}
    try:
        replay_json(bad)
        raise AssertionError('accepted bad destabilization')
    except VerifyError:
        ok += 1
    # wrong end state must fail
    bad2 = dict(cert2); bad2['end'] = [[2], [1]]
    try:
        replay_json(bad2)
        raise AssertionError('accepted swapped end state')
    except VerifyError:
        ok += 1
    # self-multiplication must fail
    try:
        State(2, [[1], [2]]).mul(0, 0)
        raise AssertionError('accepted self multiplication')
    except VerifyError:
        ok += 1
    # conjw expansion equals direct conjugation
    s = State(2, [[1, 2], [2]]); s.conjw(0, [1, -2, 1])
    assert s.rels[0] == reduce_word([1, -2, 1, 1, 2, -1, 2, -1]); ok += 1
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--lisitsa', nargs='*')
    ap.add_argument('--expect-end', default=None)
    ap.add_argument('--shehper', action='store_true')
    ap.add_argument('--json', nargs='*')
    ap.add_argument('--output', default=None)
    args = ap.parse_args()
    out = {'implementation': 'A (integer words, stack reduction)'}
    if args.selftest:
        out['selftest_passed'] = selftest()
    if args.shehper:
        r = replay_shehper()
        out['shehper'] = {k: v for k, v in r.items() if k != 'trace'}
        out['shehper_trace_sha256'] = hashlib.sha256(json.dumps(r['trace']).encode()).hexdigest()
    for path in args.lisitsa or []:
        out.setdefault('lisitsa', []).append(replay_lisitsa(path, args.expect_end))
    for path in args.json or []:
        out.setdefault('json', []).append(dict(file=path, **{k: (v if k != 'end' else str(v)) for k, v in replay_json(json.load(open(path))).items()}))
    text = json.dumps(out, indent=1, sort_keys=True)
    print(text)
    if args.output:
        open(args.output, 'w').write(text + '\n')


if __name__ == '__main__':
    try:
        main()
    except VerifyError as exc:
        print('VERIFY FAILED:', exc, file=sys.stderr)
        sys.exit(1)
