"""Sew the moving cuff to a source cuff, keeping the child decisions in two face budgets."""
from pathlib import Path
import argparse,json,os,subprocess
from round22_ak3_atlas import Atlas,execute,sew
from round22_ak3_branch import forced
from round22_ak3_shared import necklace,inverse
from round22_ak3_disks_collect import digest,dump
class RimAtlas(Atlas):
    def __init__(self,w,dest,variant):
        super().__init__(w,dest,variant);self.progs={};self.known={};self.folder=w/'rim-oracle';self.folder.mkdir(exist_ok=True)
        self.all=subprocess.Popen([w/'atlasbin','all'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    def close(self):
        for p in [self.all,*self.progs.values()]:p.stdin.close();p.wait()
        super().close()
    def set_pair(self,pair):
        self.pair=pair;self.labs=[[necklace(u),necklace(inverse(u))] for u in pair];self.types={q for tt in self.labs for q in tt}
        if not self.progs:
            for p in ['area','disk']:
                self.progs[p]=subprocess.Popen([self.w/p],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=dict(os.environ,AK_DISK_CACHE='3500000'))
    def positive(self,ws):
        key=digest(ws);f=self.folder/(key+'.json')
        if key in self.known:return self.known[key]
        if f.exists():val=json.loads(f.read_bytes())['hit']
        else:
            other=[q for q in ws if q not in self.types]
            if not other:
                assert all(ws.count(a)==ws.count(b) for a,b in self.labs);return True
            assert len(other)==1
            budgets=[sum(ws.count(q) for q in labels) for labels in self.labs];record={}
            cached=self.w/'hybrid/nodes'/(key+'.json')
            if cached.exists():
                node=json.loads(cached.read_bytes());assert list(ws)==node['words'];val=node['hit'];record={'sphere_node':key}
            else:
                line=' '.join([*self.pair,other[0],*map(str,budgets)])+'\n'
                verdict=[]
                for p,proc in self.progs.items():
                    proc.stdin.write(line);proc.stdin.flush();ans=proc.stdout.readline().split(maxsplit=4)
                    h,j,s,n=map(int,ans[:4]);verdict.append(bool(h));record[p]=[j,s,n]
                assert verdict[0]==verdict[1];val=verdict[0]
            dump(f,dict(words=ws,hit=val,**record))
        self.known[key]=val;return val
    def positive_menu(self,ws):
        other=[i for i,q in enumerate(ws) if q not in self.types]
        if not other:return super().positive_menu(ws)
        assert len(other)==1;i=other[0];u=ws[i];remaining=set(ws);remaining.discard(u)
        choices=[p for p in range(len(u)) if forced(ws,i,p)]
        p=min(choices,key=lambda k:sum(v.count(u[k].swapcase()) for v in remaining)) if choices else -1
        self.all.stdin.write(' '.join(map(str,[i,p,*ws]))+'\n');self.all.stdin.flush()
        arr=list(map(int,self.all.stdout.readline().split()));steps=[arr[k:k+4] for k in range(4,len(arr),4)]
        good=[]
        # Detect a genuine allowed empty seam before spending time on unrelated menus.
        if self.variant!='skip':
            for z in steps:
                child,_,_,merged=sew(ws,z)
                if not merged and self.positive(child):
                    from round22_ak3_atlas import Pinch
                    dump(self.dest/'nodes'/(digest(ws)+'.json'),dict(words=ws,pinch=True));raise Pinch
        for z in steps:
            child,_,_,merged=sew(ws,z)
            if self.positive(child):good.append(z)
        return [i,p,len(steps),len(good),*(k for z in good for k in z)]
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('work',type=Path);a.add_argument('folder',type=Path);a.add_argument('out',type=Path);a.add_argument('names',nargs='+')
    v=a.parse_args();execute(v.work,v.folder,v.out,v.names,RimAtlas)
