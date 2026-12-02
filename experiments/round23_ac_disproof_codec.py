"""Lossless compact representation of schedule-by-gap-mask tables."""


def pack(rows):
    masks=sorted(next(iter(rows.values())))
    schedules={s:''.join(str(row[m]) for m in masks) for s,row in rows.items()}
    return {'gap_masks':masks,'first_excluding_depth':schedules}


def unpack(data):
    if 'gap_masks' not in data:
        return data
    masks=data['gap_masks']
    return {s:{m:(c if c=='+' else int(c)) for m,c in zip(masks,codes)}
            for s,codes in data['first_excluding_depth'].items()}
