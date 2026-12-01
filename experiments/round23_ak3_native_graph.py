"""Run the Rust precedence verifier over a separately constructed filtered automaton."""
from array import array
from itertools import combinations
from functools import lru_cache
import ctypes,os
@lru_cache(None)
def library(path):
    dll=ctypes.CDLL(path);dll.verify_graph.argtypes=(ctypes.c_void_p,ctypes.c_size_t);dll.verify_graph.restype=ctypes.c_uint
    return dll
def screen(model,trials,flags,cap,forbid):
    G,phys,who=model;payload=array('i',(len(G),sum(1<<(k-1) for k in forbid)));names={}
    for i,edges in enumerate(G):
        ident=-1 if phys[i] is None else names.setdefault(phys[i],len(names))
        payload.extend((ident,who[i]))
        for c in 'xXyY':
            arcs=edges.get(c,());payload.append(len(arcs));payload.extend(t for p in arcs for t in p)
    queries={};plans=[]
    for k,alts in enumerate(trials):
        rules=[]
        if flags>>k&1:
            for alt in alts:
                req=set()
                for mv in alt:
                    for n in range(2,min(len(mv),cap)+1):
                        for p in combinations(mv,n):req.add(queries.setdefault(p,len(queries)))
                rules.append(sorted(req))
        plans.append(rules)
    payload.append(len(queries))
    for q in queries:payload.append(len(q));payload.extend(v for xy in q for v in xy)
    payload.append(len(plans))
    for alts in plans:
        payload.append(len(alts))
        for r in alts:payload.append(len(r));payload.extend(r)
    return library(os.environ['R23_GRAPH_AUDIT']).verify_graph(*payload.buffer_info())
