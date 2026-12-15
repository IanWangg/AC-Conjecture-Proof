# Round 44 (track public): the 56 programme / public candidate presentations matched against the public lists
# (prints "name r1,r2"; capital letters are inverses).  Usage: python3 -I -B round44_public_candidates.py > cands.txt
import sys
def pw(c, n):
    if n >= 0: return c * n
    return {'x':'X','y':'Y'}[c] * (-n)
W = 'xyXYYYXYYYXyxyyy'
C = []
C += [('C4','xxxxyXy','xyyyxYY'), ('F3=R107','xxxxyXy','xyyyyxYYY'), ('U18a','xxxyXXy','xyyyyyyxYYY'),
      ('V20a','xxxxYXXXY','xyyyxYYYYYY'), ('V20b=F5','xxxxYXY','xyyyyyxYYYYYY'), ('V20c','xxxYXXY','xyyyyxYYYYYYY'),
      ('V22=F6','xxxxYXY','xyyyyyyxYYYYYYY'), ('R137','xxxyXXy','xyyyyyxYY'), ('R48','xxxyXXy','xyXYYYXy'),
      ('R325','xxyXYXy','xyXyyXYYY'), ('C3','xxxxyyyyyyy','xxyXy'), ('U18c','xxyXy','xyyyyyyyxYYYY'),
      ('U17(elim)','xxxyXYXy','xyyyyxYYY'), ('U18b(triv)','xxxyy','xyyyyyyxYYYYY'),
      ('V20a-decisive','XYXYXYXyxyxyxy','XYYYYXyyyyy'),
      ('C1','xxxxyXXXy','xyyyyyyyxYYYY'), ('C2(nontriv)','xxxxxyXXy','xyyyyyyyxYYYYYY'),
      ('AK3','xxxYYYY','xyxYXY'), ('AK4','xxxxYYYYY','xyxYXY'), ('AK5','xxxxxYYYYYY','xyxYXY'),
      ('P1','XyyxYYY','xYXXyxx'), ('P2','XyyxYYY','xyXXyxx'), ('MS3(Yx2Y)','XyyyxYYYY','xYXXY'),
      ('MS3(yx2y)','XyyyxYYYY','Xyxxy'), ('P25(Shehper)','XYxYXyxYYxyXy','YXyyXYxyxYYx')]
for c in range(2, 13):
    C.append((f'F{c}', 'xxxxyXy', 'y'*(c+1) + 'x' + 'Y'*c + 'x'))
for n in range(4, 15):
    tag = 'E(%d)%s' % (n, '(nontriv)' if (2*n-1) % 5 == 0 else '')
    C.append((tag, pw('x', n) + 'y' + pw('x', 1-n) + 'y', W))
for n in range(4, 13):
    r1 = pw('x', n-1) + 'y' + pw('x', 2-n) + 'yyy' + 'x' + 'yyy' + 'x' + 'Y' + 'X' + 'YYY'
    r2 = pw('x', n) + 'yy' + pw('x', 2-n) + 'yyy' + 'x' + 'yyy' + 'x' + 'Y' + 'X' + 'YY'
    C.append((f'B_{n}', r1, r2))
for name, a, b in C:
    print(f'{name} {a},{b}')
