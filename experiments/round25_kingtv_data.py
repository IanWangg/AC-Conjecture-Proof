#!/usr/bin/env python3
"""Round 25 kingtv: special polyhedra used in the computations (Matveev coding = list of cyclic
sequences of signed edge numbers, one per 2-stratum).

Sources:
  * King, Ideal Turaev-Viro invariants, arXiv math/0509187, Sec. 8 (lens space spines);
  * Fagan-McCammond, arXiv 2611.31420, Table 1 (the 7-vertex AK(3) fake surface Y7), converted
    below from vertex-subscript attaching maps to signed edge sequences.
"""

KING_L72 = [[1, 1, 2, -3], [1, 3, -4, -4, -2], [2, -4, -3]]
KING_L83 = [[1, 1, 2, -3], [1, 3, -4, -2], [2, -4, -4, -3]]
KING_L83_L72 = [[1, 1, 2, -3], [1, 3, -7, -16, -15, -4, -2], [2, -7, -6, -5, -4, -7, 17, 18, -4, -3],
                [8, 8, 9, -10], [8, 10, -14, -17, -16, -11, -14, 18, 15, -11, -9],
                [9, -14, -13, -12, -11, -10], [15, 12, -5], [16, -6, -12], [17, -13, 6], [18, 5, 13]]
KING_L83_L83 = [[1, 1, 2, -3], [1, 3, -7, -16, -15, -4, -2], [2, -7, -6, -5, -4, -7, 17, 18, -4, -3],
                [8, 8, 9, -10], [8, 10, -14, -13, -12, -11, -9],
                [9, -14, -17, -16, -11, -14, 18, 15, -11, -10], [15, 12, -5], [16, -6, -12], [17, -13, 6],
                [18, 5, 13]]

# Fagan-McCammond Table 1 (Y7): faces given by two vertex paths from source to sink in the Cayley
# graph of Z/7 with generators {1,2}.
FM_Y7_TABLE = [
    ([4, 5, 0, 1], [4, 6, 1]),
    ([2, 3, 5], [2, 4, 5]),
    ([5, 6, 1, 3], [5, 0, 2, 3]),
    ([1, 2, 4, 6], [1, 3, 5, 6]),
    ([6, 0, 2], [6, 1, 2]),
    ([3, 4, 6, 0], [3, 5, 0]),
    ([0, 1, 3, 4], [0, 2, 4]),
    ([1, 2, 3, 4, 5, 6, 0], None),   # the 7-gon [1 2 3 4 5 6 7], 7 = 0 (closed loop)
]


def cayley_edge(i, j, m):
    """signed edge number for the step v_i -> v_j in Cay(Z/m,{1,2}):
    e_i : v_i -> v_{i+1} has number i+1, s_i : v_i -> v_{i+2} has number m+i+1."""
    if (j - i) % m == 1:
        return i + 1
    if (j - i) % m == 2:
        return m + i + 1
    if (i - j) % m == 1:
        return -(j + 1)
    if (i - j) % m == 2:
        return -(m + j + 1)
    raise ValueError((i, j))


def fm_faces(table, m):
    faces = []
    for p1, p2 in table:
        if p2 is None:
            cyc = p1 + [p1[0]]
            faces.append([cayley_edge(cyc[k], cyc[k + 1], m) for k in range(len(cyc) - 1)])
        else:
            w = [cayley_edge(p1[k], p1[k + 1], m) for k in range(len(p1) - 1)]
            back = list(reversed(p2))
            w += [cayley_edge(back[k], back[k + 1], m) for k in range(len(back) - 1)]
            faces.append(w)
    return faces


FM_Y7 = fm_faces(FM_Y7_TABLE, 7)
