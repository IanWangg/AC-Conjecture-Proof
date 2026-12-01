"""Read elapsed wall time and process-tree memory samples from recorded memory-guard logs."""
from pathlib import Path
import json,re,sys
def build(w):
    groups={'five_ports':['ports-check.log','ports.log','contact-audit.log','distribution-contacts.log','distribution-ports_check.log'],'five_centered':['deep-audit-final-*.log','deep-ABAB-*.log','pair-layers-*.log','pair-audit-*.log'],
        'five_external':['tripod-layers-[0-5].log','tripod-audit-[0-5].log','star-layers-ABAB-07-05.log','star-check-[0-2].log'],
        'five_fresh_external':['fresh-star-*.log','fresh-tripod-*.log'],'six_fixed':['fixed-six-*.log','prefix-4-*.log','prefix-5-*.log','prefix-final.log','power-verified-specialization.log','corridor-prefix.log','fixed-six-audit.log'],
        'six_switch':['switch-macro-*.log','switch-check-*.log','switch-triple-audit.log','final-fork-*.log','final-joint-*.log','joint-audit--1-*.log','switch-audit-single-*.log','switch-cases-*-single-*.log','switch-sign-final-*.log','switch-sign-native-*.log','switch-partition-index.log','additional-profile-4.log','top-audit-4.log','aaabaa-*.log','extra-macro-*.log','switch-partition-replay.log','extra-ports-*.log','fourth-controls-final.log','cold-extra-interval.log','cold-extra-full-ports.log','extra-sectors-*.log'],
        'six_census':['register-four.log','register-final.log','surface-audit.log','surface-update.log','surface-close.log','receipts-final.log','cold-register-final.log','dual-audit.log','raw-sample.log','actual-extension-*.log','target-aabbb-*.log'],
        'six_endpoints':['branch-area.log','branch-disk.log','branch-geometric.log','branch-search.log','branch-verify.log','endpoint-area.log','endpoint-disk.log','endpoint-geometric.log']}
    out={}
    for group,globs in groups.items():
        rs={}
        for pat in globs:
            for f in w.glob(pat):
                s=f.read_text(errors='replace');real=re.findall(r'^real ([.\d]+)$',s,re.M);mem=re.findall(r'sampled peak RSS (\d+) KiB',s)
                if real and mem:rs[f.name]=dict(wall_seconds=float(real[-1]),sampled_peak_rss_KiB=int(mem[-1]))
        out[group]=rs
    out={'units':'Elapsed wall seconds per completed timed invocation. Peak is sampled aggregate RSS (KiB) of that guarded process tree. Concurrent jobs overlap.', 'campaigns':out}
    Path('results/round23_ak3_timing.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':build(Path(sys.argv[1]))
