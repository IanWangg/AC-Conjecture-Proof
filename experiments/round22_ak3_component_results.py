"""Archive independently decided gluing charts for the two double-pair spherical equations."""
from pathlib import Path
import argparse
import gzip
import json
from round22_ak3_bundle import gzip_json, files, dump

ARCHIVES = {
    'component-audit': 'component_bridges',
    'touch-audit': 'three_piece_contacts',
}

def main(work, restore):
    for folder, label in ARCHIVES.items():
        archive = Path('certificates') / f'round22_ak3_{label}.json.gz'
        if restore:
            for name, receipt in json.loads(gzip.decompress(archive.read_bytes())).items():
                dump(work / folder, name, receipt)
            continue
        data = files(work / folder)
        for receipt in data.values():
            assert not any(receipt['contacts'][1:])
            for key, counts in receipt['tests'].items():
                if int(key) >= receipt['depth']:
                    assert not any(counts[1:])
        gzip_json(archive, data)
        print(folder, len(data))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('work', type=Path)
    parser.add_argument('--restore', action='store_true')
    args = parser.parse_args()
    main(args.work, args.restore)
