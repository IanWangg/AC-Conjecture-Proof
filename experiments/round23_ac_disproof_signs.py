"""Normalize the order of signs within each homogeneous run."""
from itertools import groupby


def canonical(word):
    runs=[(axis,''.join(group)) for axis,group in groupby(word,key=str.lower)]
    out=[]
    for j,(axis,run) in enumerate(runs):
        positive=run.count(axis) if j+1<len(runs) else (len(run)+1)//2
        negative=len(run)-positive
        pairs=min(positive,negative)
        out.append((axis+axis.upper())*pairs+axis*(positive-pairs)+axis.upper()*(negative-pairs))
    return ''.join(out)
