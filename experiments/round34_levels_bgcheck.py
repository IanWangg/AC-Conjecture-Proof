"""Round 34 (levels): Independent second check (stack-based Britton reduction, matrix model of BS(1,2)) of the Baumslag-Gersten identities.
BG = <x, y | y x Y x y X Y X X>, a = x, t = y, b = y x Y; B = <a,b> = BS(1,2) = {[[2^n, q],[0,1]]}, a = [[1,1],[0,1]],
b = [[2,0],[0,1]].  t a^k T = b^k, T b^k t = a^k."""
from fractions import Fraction as F
import sys
def mm(A, B):
    return ((A[0][0]*B[0][0], A[0][0]*B[0][1] + A[0][1]), (0, 1))
I = ((F(1), F(0)), (0, 1)); Am = ((F(1), F(1)), (0, 1)); Ami = ((F(1), F(-1)), (0, 1))
def is_I(M): return M[0][0] == 1 and M[0][1] == 0
def in_A(M): return M[0][0] == 1 and M[0][1].denominator == 1          # a^k, k = M[0][1]
def in_B(M): return M[0][1] == 0 and (M[0][0].numerator & (M[0][0].numerator - 1) == 0) and (M[0][0].denominator & (M[0][0].denominator - 1) == 0)
def log2(fr):
    n, d = fr.numerator, fr.denominator
    return n.bit_length() - 1 if d == 1 else -(d.bit_length() - 1)
def trivial(word):
    stack = [I]                     # stack = [g0, e1, g1, ..., er, gr]
    for ch in word:
        if ch in 'xX':
            stack[-1] = mm(stack[-1], Am if ch == 'x' else Ami)
        else:
            e = 1 if ch == 'y' else -1
            if len(stack) >= 3 and stack[-2] == -e:
                g = stack[-1]
                if stack[-2] == 1 and in_A(g):          # t a^k T -> b^k
                    k = int(g[0][1]); h = ((F(2) ** k, F(0)), (0, 1))
                elif stack[-2] == -1 and in_B(g):       # T b^k t -> a^k
                    k = log2(g[0][0]); h = ((F(1), F(k)), (0, 1))
                else:
                    stack += [e, I]; continue
                stack.pop(); stack.pop(); stack[-1] = mm(stack[-1], h)
            else:
                stack += [e, I]
    return len(stack) == 1 and is_I(stack[0])
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(w): return ''.join(INV[c] for c in reversed(w))
if __name__ == '__main__':
    u = 'yxYxyXYXX'
    assert trivial(u) and trivial(u * 3) and trivial(inv(u)) and not trivial('xyxY' + 'XyXY') and not trivial('x') and not trivial('yxY')
    P = 'yyXYYyxYyyxYY'   # b2^-1 b1 b2 (unreduced: b2^-1 = yyXYY, b1 = yxY, b2 = yyxYY)
    q = 'x'
    Rb = 'yyxYXyXYxYXyxxyXYXyxYXYx'   # sigma^-1(R_L24_53)
    w = 'xyxY'
    print('(1) P^2 q P^-2 q^-2 = 1 in BG:', trivial(P + P + q + inv(P) + inv(P) + inv(q) + inv(q)))
    print('(2) w Rb w^-1 = P^-1 q in BG:', trivial(w + Rb + inv(w) + inv(inv(P) + q)))
    print('    control: w Rb w^-1 = q^-1 P ?', trivial(w + Rb + inv(w) + inv(inv(q) + P)))
