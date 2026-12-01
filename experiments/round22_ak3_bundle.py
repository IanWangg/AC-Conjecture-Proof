"""Pack or restore equation checkpoints; no failed job is a negative verdict."""
import argparse
from collections import Counter,defaultdict
import gzip,hashlib,json,re,subprocess,time
from pathlib import Path
from round22_ak3_controls import MODES
from round22_ak3_menu import menu
from round22_ak3_shared import necklace,reorder,reduce,audit,spherical_factors

CAT=Path('certificates/round18_ak3_c33_low20.tsv')
BUNDLE=Path('certificates/round22_ak3_spheres.json.gz')
DETAIL=Path('certificates/round22_ak3_realization.json.gz')
SUMMARY=Path('results/round22_ak3_products.json')

def gzip_json(path,value):
    with gzip.GzipFile(str(path),'wb',mtime=0) as out:out.write(json.dumps(value,separators=(',',':')).encode())
def load(path):return json.loads(path.read_bytes())
def files(folder):return {p.stem:load(p) for p in sorted(folder.glob('*.json'))}
def dump(folder,name,v):
    folder.mkdir(parents=True,exist_ok=True)
    (folder/(name+'.json')).write_text(json.dumps(v,separators=(',',':')))

def collect(work):
    five={};high={}
    for store,folders in [(five,['contract-results','split-results']),(high,['high-contract','high-split'])]:
        for label,folder in zip(['contract','split'],folders):
            for key,v in files(work/folder).items():store.setdefault(key,{})[label]=v
    for mode in ('area','disk','packed'):
        for k,v in files(work/(mode+'-results')).items():five.setdefault(k,{})[mode]=v
    tops=files(work/'hybrid/top');nodes={}
    def include(key):
        if key in nodes:return
        v=load(work/'hybrid/nodes'/(key+'.json'));nodes[key]=v
        for h in v.get('children',[]):include(h)
        if 'child' in v:include(v['child'])
    for k,v in tops.items():
        five.setdefault(k,{})['node']=v['node'];include(v['node'])
    amplified={}
    for folder in ['high-amplify','five-amplify','high-trees','five-trees']:
        for k,v in files(work/folder).items():amplified[folder+'/'+k]=v;include(v['node'])
    # A concurrent run in a different pivot/cache configuration may finish
    # later on the same source. Use the archived run for both table and DAG.
    for node in nodes.values():
        if node['method']!='disk':continue
        for solver,check in node['checks'].items():
            if 'from_case' not in check:continue
            current=five[check['from_case']][solver]
            assert current['hit']==check['hit']
            fields=[t for t in ('joins','splits','visits') if t in check]
            if all(current[t]==check[t] for t in fields):continue
            original={t:check[t] for t in fields}
            if all(node.get(t)==check[t] for t in ('joins','splits')):
                node.update({t:current[t] for t in ('joins','splits')})
            check.update({t:current[t] for t in fields})
            check['earlier_run']=original
    four={m:load(work/(m+'.json')) for m in ['AAB','ABA','ABB'] if (work/(m+'.json')).exists() and (work/(m+'.json')).stat().st_size}
    bundle=dict(format=1,source_sha256=hashlib.sha256(CAT.read_bytes()).hexdigest(),
                round21=four,round21_cases=(files(work/'legacy-ABA-cases') if 'ABA' not in four else {}),round21_charts=files(work/'legacy-charts'),round21_partial=({'ABA':files(work/'legacy-ABA-rows')} if 'ABA' not in four else {}),higher=high,five=five,nodes=nodes,amplified=amplified)
    details={}
    for folder in ['high-refine2','five-refine','high-shadow','five-shadow']:
        details[folder]=files(work/folder)
    for folder in sorted(work.glob('bridge*-*')):
        if folder.is_dir():details[folder.name]=files(folder)
    for folder in sorted(work.glob('braid-*')):
        if folder.is_dir():details[folder.name]=files(folder)
    return bundle,details

def restore(work,b):
    for folder,items in [('higher',b['higher']),('five',b['five'])]:
        for key,entry in items.items():
            for typ in ['contract','split']:
                if typ in entry:dump(work/(('high-'+typ) if folder=='higher' else (typ+'-results')),key,entry[typ])
            for typ in ('area','disk','packed'):
                if typ in entry:dump(work/(typ+'-results'),key,entry[typ])
            if 'node' in entry:dump(work/'hybrid/top',key,dict(node=entry['node'],hit=b['nodes'][entry['node']]['hit']))
    for key,v in b['nodes'].items():dump(work/'hybrid/nodes',key,v)
    for m,v in b['round21'].items():dump(work,m,v)
    for k,v in b.get('round21_cases',{}).items():dump(work/'legacy-ABA-cases',k,v)
    for k,v in b.get('round21_charts',{}).items():dump(work/'legacy-charts',k,v)
    for m,data in b.get('round21_partial',{}).items():
        for k,v in data.items():dump(work/('legacy-'+m+'-rows'),k,v)
    for name,v in b['amplified'].items():
        folder,k=name.split('/');dump(work/folder,k,v)

def summary(b,details):
    src=[s.split() for s in CAT.read_text().splitlines()];all_tables={};audit_rows={}
    def node_counts(key,seen):
        if key in seen:return 0,0,0
        seen.add(key);v=b['nodes'][key];method=v['method']
        joins=v.get('joins',0);splits=v.get('splits',0);dual=int(method in ('curvature','learned','circuits','links','arcs') or (method=='mask' and bool(v.get('dual'))))
        child=v.get('children',[])+([v['child']] if 'child' in v else [])
        joins+=(0 if method in ('marking','inclusion') else len(child))
        for h in child:
            j,s,d=node_counts(h,seen);joins+=j;splits+=s;dual+=d
        return joins,splits,dual
    for scope,items,modes in [('higher',b['higher'],['AB','AAA','AAB','ABA','ABB']),('five',b['five'],MODES)]:
        tables={};rows={}
        for mode in modes:
            tab=Counter();byrow={};indices=range(1,10) if scope=='five' else range(10,69 if mode=='AAA' else 85)
            for row in indices:
                counts=Counter()
                for i,e in enumerate(menu(mode,src[row-1])):
                    name=f'{mode}-{row:02}-{i:02}'
                    entry=items.get(name,{});d=entry.get('contract');s=entry.get('split')
                    node=b['nodes'].get(entry.get('node'))
                    answers=[z['hit'] for z in (d,s,node,entry.get('area'),entry.get('disk'),entry.get('packed')) if z is not None]
                    assert len(set(answers))<=1,name
                    counts['menu']+=1
                    if not answers:continue
                    counts['decided']+=1;hit=answers[0];counts['hits']+=int(hit)
                    if d and s:
                        counts['direct']+=1;counts['joins']+=d['joins']
                        counts['verified']+=1
                    elif node:
                        counts['hybrid']+=1;j,_,duals=node_counts(entry['node'],set())
                        counts['joins']+=j;counts['curvature_nodes']+=duals
                        counts['verified']+=1
                    else:
                        primary=d or entry.get('area') or entry.get('disk') or entry.get('packed') or s
                        counts['joins']+=primary['joins']
                        if hit and d:counts['verified']+=1
                    if hit:
                        if d and 'witness' in d:proof=d['witness']
                        elif node and 'factors' in node:
                            proof=reorder(node['words'],node['factors'],list(map(necklace,e['boundary'])))
                        else:continue
                        checked=audit(src[row-1],mode,e,proof)
                        audit_rows[name]=[dict(signs=x['signs'],distinct_classes=x['distinct_classes'],lift=x['lift']) for x in checked]
                        counts['replayed']+=1
                byrow[row]=dict(counts);tab.update(counts)
            tables[mode]=dict(total=dict(tab),rows=byrow)
        all_tables[scope]=tables
    details['witness_gluing']=audit_rows
    return dict(tables=all_tables,source_rows=84,menu_sha256=b['source_sha256'],
                original_four={m:{str(energy):dict(equations=sum(v['equations'] for v in rows),
                    contractions=sum(v['contractions'] for v in rows),witnesses=sum(len(v['hits']) for v in rows))
                    for energy in [19,20] for rows in [[v for v in r['rows'] if sum(map(len,v['source']))==energy]]}
                    for m,r in b['round21'].items()})

def resources(work):
    logs={}
    for path in work.glob('*.log'):
        txt=path.read_text(errors='replace')
        p=re.search(r'Job (\d+) sampled peak RSS (\d+) KiB',txt)
        if not p:continue
        start,end=map(int,subprocess.check_output(['stat','-c','%W %Y',path],text=True).split())
        logs[path.stem]=dict(wall_seconds=end-start,sampled_peak_kib=int(p[2]))
    return dict(jobs=logs,aggregate=load(work/'aggregate.json') if (work/'aggregate.json').exists() else None)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('work',type=Path);parser.add_argument('--restore',action='store_true')
    args=parser.parse_args()
    if args.restore:
        restore(args.work,json.loads(gzip.decompress(BUNDLE.read_bytes())))
        for folder,entries in json.loads(gzip.decompress(DETAIL.read_bytes())).items():
            if folder=='witness_gluing':continue
            for k,v in entries.items():dump(args.work/folder,k,v)
    else:
        b,d=collect(args.work);s=summary(b,d);s['resources']=resources(args.work)
        gzip_json(BUNDLE,b);gzip_json(DETAIL,d);SUMMARY.write_text(json.dumps(s,indent=1)+'\n')
