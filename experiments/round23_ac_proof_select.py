"""Select witnesses meeting the earlier necessary outer-coordinate tests."""

from round23_ac_proof_couple import *
from round22_ac_proof_middle import signature, power
from functools import cache


@cache
def menus():
    even = json.loads((ROOT / "round21_ac_proof_wirtinger_even.json").read_text())
    odd = json.loads(
        (ROOT / "round20_ac_proof_wirtinger_small_powers.json").read_text()
    )["third_power_conditions"]
    comms = [comm(i, j) for i, j in combinations("uvw", 2)]
    ans = {}
    for q in [(1, 0, 1), (1, 1, 1)]:
        prefix = "Uvw" + "".join(power(w, i) for w, i in zip(comms, q))
        for bits in product(range(2), repeat=8):
            if sum(bits[i] for i in (2, 3, 5, 6)) % 2:
                continue
            ans[
                signature(
                    prefix
                    + "".join(w * i for w, i in zip(even["weight_three_words"], bits)),
                    2,
                    3,
                )
            ] = (q, bits)
    tern = {
        signature("uuvw" + "".join(power(w, i) for w, i in zip(comms, q)), 3, 2): q
        for q in product(range(3), repeat=3)
        if all(
            list(q) not in rows
            for rows in odd[
                "rejected_second_degree_commutator_coordinates_by_alpha_over_3"
            ].values()
        )
    }
    return ans, tern


def coord(row):
    s, x, y = row
    v = fibre(red(inv(expand(x, a, b)) + expand(y, b, c)))
    if s < 0:
        v = inv(v)
    a2, a3 = menus()
    return a2.get(signature(v, 2, 3)), a3.get(signature(v, 3, 2))


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    result = []
    for f in sorted(folder.glob("*.json"), key=lambda p: int(p.stem)):
        z = json.loads(f.read_text())
        if "row" in z and all(coord(z["row"])):
            result.append(z["row"])
    print(json.dumps(dict(survivors=result)))
