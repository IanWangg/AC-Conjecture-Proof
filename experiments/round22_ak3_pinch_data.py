"""Read a completed complementary surface calculation independently of the parent atlas."""
from pathlib import Path
def chart_path(work,folder,name):
    done=work/folder/'top'/(name+'.json')
    if done.exists():return done
    return work/folder/'complements'/(name+'.json')
