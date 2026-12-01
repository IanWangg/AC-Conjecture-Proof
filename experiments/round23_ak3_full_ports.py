"""Independently cover the complete port menu used for the four-transport complement-centered test."""
from pathlib import Path
import json,sys
from round23_ak3_sectors_verify import reproduce
def run(w):
    d=w/'switch-atlas/6';assert (d/'fourth.ports.0').read_bytes()==(d/'base.ports.0').read_bytes()
    v=reproduce(d,'fourth',0,15,w/'sectors-check');(d/'full-ports-verified.json').write_text(json.dumps(v));print(v)
if __name__=='__main__':run(Path(sys.argv[1]))
