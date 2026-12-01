"""All normalized height histories, independently by crossing times and compositions."""
from itertools import combinations
from collections import Counter
import json

def words():
    direct={}
    for a,b,c,d in combinations(range(1,17),4):
        if c-b+1<5:continue
        h=''.join(str(2+(a<=t<d)+(b<=t<c)) for t in range(17))
        direct[h]=c-b+1
    by_parts={}
    for width in range(5,15):
        n=14-width
        for i in range(n+1):
            for j in range(n-i+1):
                for k in range(n-i-j+1):
                    h='2'*(i+1)+'3'*(j+1)+'4'*(width-1)+'3'*(k+1)+'2'*(n-i-j-k+1)
                    by_parts[h]=width
    assert direct==by_parts and len(direct)==715
    return direct
if __name__=='__main__':
    print(json.dumps(dict(by_width=Counter(words().values()),words=sorted(words())),indent=1))
