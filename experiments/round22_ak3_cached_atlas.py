"""Choose one rim site by already checked child diagrams and inverse-coordinate cache hits."""
from pathlib import Path
import argparse,json
from round22_ak3_disk_atlas import DiskAtlas,candidates,parts
from round22_ak3_atlas import execute,sew
from round22_ak3_branch import forced
from round22_ak3_shared import necklace,inverse
from round22_ak3_disks_collect import digest,dump
class CachedAtlas(DiskAtlas):
    def cached(self,words):
        key=digest(words)
        if key in self.known:return self.known[key]
        for group in ['rim-oracle','hybrid/nodes']:
            p=self.w/group/(key+'.json')
            if p.exists():
                v=json.loads(p.read_bytes())['hit'];self.known[key]=v;return v
    def positive(self,words):
        val=self.cached(words)
        if val is not None:return val
        rev=tuple(sorted(necklace(inverse(u)) for u in words));val=self.cached(rev)
        if val is None:return super().positive(words)
        self.known[digest(words)]=val
        return val
    def pivot_for(self,ws,i):
        p0,c0=super().pivot_for(ws,i)
        if len(ws)<7:return p0,c0
        u=ws[i];other=set(ws[:i]+ws[i+1:]);strong=[p for p in range(len(u)) if forced(ws,i,p)]
        opts=[(p,[]) for p in strong] if strong else [(p,list(candidates(ws,i,p))) for p in range(len(u))]
        opts.sort(key=lambda z:sum(v.count(u[z[0]].swapcase()) for v in other)+len(z[1]))
        best=None
        for p,cs in opts[:8]:
            self.all.stdin.write(' '.join(map(str,[i,p,*ws]))+'\n');self.all.stdin.flush()
            a=list(map(int,self.all.stdout.readline().split()));known=unknown=0
            choices={sew(ws,a[j:j+4])[0] for j in range(4,len(a),4)}
            for v in choices:
                h=digest(v);x=self.cached(v)
                if x is None:x=self.cached(tuple(sorted(necklace(inverse(q)) for q in v)))
                if x is False or (self.dest/'nodes'/(h+'.json')).exists():continue
                if x is None:unknown+=1
                else:known+=1
            score=(unknown*5+known*3+len(cs)*2, len(choices)+len(cs),p)
            if best is None or score<best[0]:best=score,p,cs
        return best[1:]
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('hits',type=Path);a.add_argument('out',type=Path);a.add_argument('names',nargs='+');v=a.parse_args();execute(v.work,v.hits,v.out,v.names,CachedAtlas)
