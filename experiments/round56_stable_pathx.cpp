// Round 56 `stable` (research/round-56-stable.md): move paths from a down53/down55 checkpoint to listed classes.
//
// A down53 / down55 checkpoint (Round 53's format, written by `down55 search ... --ckpt FILE`) stores every class
// with V < CAP exactly, with the stored parent and the kind of the move that produced it.  For every class of a
// class list ("tw V code", canonical codes as written by --dump) that is stored in the checkpoint, this program
// follows the parents back to the start and writes the path in the format of round33_stable_mm --path (polyhedra
// stepK_KIND in Round 33's slot format), so that experiments/round33_stable_pathverify.py can check every step.
// Classes not stored (top-level V = CAP classes are kept only as fingerprints) are reported as NOTSTORED.
//
// The checkpoint reader is down55's (header, records, parents, kinds; the fingerprint table and queue are skipped).
//
// Build: sed 's/^int main(int argc, char\*\* argv) {/int down55_main(int argc, char** argv) {/' \
//          experiments/round55_stable_down.cpp > SRC/round55_stable_down_nomain.cpp
//        g++ -O2 -march=native -std=c++17 -I experiments -I SRC -o pathx56 experiments/round56_stable_pathx.cpp
// Usage: pathx56 CKPT CAP LT OUTPREFIX [--rows a:b]
#include <bits/stdc++.h>
// round55_stable_down_nomain.cpp is round55_stable_down.cpp with its main renamed (made at build time, see Build)
#include "round55_stable_down_nomain.cpp"

int main(int argc, char** argv) {
    m35::init_perms();
    if (argc < 5) { fprintf(stderr, "usage: pathx56 CKPT CAP LT OUTPREFIX [--rows a:b]\n"); return 1; }
    string ck = argv[1];
    CAP = atoi(argv[2]);
    RECB = 1 + (44 * CAP + 7) / 8;
    string lt = argv[3], pre = argv[4];
    int r0 = 1, r1 = INT_MAX;
    for (int i = 5; i + 1 < argc; i += 2) if (string(argv[i]) == "--rows") sscanf(argv[i + 1], "%d:%d", &r0, &r1);
    FILE* f = fopen(ck.c_str(), "rb");
    if (!f) { fprintf(stderr, "cannot open checkpoint\n"); return 1; }
    CkHeader H;
    rd(f, &H, sizeof H);
    if (memcmp(H.magic, "DOWN53CK", 8) != 0) { fprintf(stderr, "bad checkpoint magic\n"); return 1; }
    if (H.cap != CAP || H.recb != RECB) { fprintf(stderr, "cap / record size mismatch\n"); return 1; }
    string sc(H.startlen, '\0'), sk(H.kindslen, '\0');
    rd(f, &sc[0], H.startlen);
    rd(f, &sk[0], H.kindslen);
    Store S;
    vector<uint8_t> r(RECB);
    for (int64_t i = 0; i < H.n; i++) { rd(f, r.data(), RECB); S.append_raw(r.data()); }
    S.parent.resize(H.n);
    S.kind.resize(H.n);
    rd(f, S.parent.data(), 4 * H.n);
    rd(f, S.kind.data(), H.n);
    fclose(f);
    S.rebuild();
    fprintf(stderr, "loaded %zu stored classes (moves %s)\n", S.n, sk.c_str());
    // the start record must be the start code
    {
        vector<uint8_t> b0(RECB);
        pack(sc, b0.data());
        if (memcmp(S.rec(0), b0.data(), RECB) != 0) { fprintf(stderr, "record 0 is not the start\n"); return 1; }
    }
    ifstream in(lt);
    string line;
    int row = 0;
    vector<uint8_t> buf(RECB);
    while (getline(in, line)) {
        if (line.empty()) continue;
        row++;
        if (row < r0 || row > r1) continue;
        istringstream is(line);
        int tw, V;
        is >> tw >> V;
        vector<int> nums;
        int x;
        while (is >> x) nums.push_back(x);
        string code(nums.size(), '\0');
        for (size_t i = 0; i < nums.size(); i++) code[i] = (char)nums[i];
        if (V >= CAP) { printf("%d NOTSTORED V=%d\n", row, V); continue; }
        pack(code, buf.data());
        size_t p = rhash(buf.data()) & S.mask, id = SIZE_MAX;
        while (S.tab[p]) {
            size_t c = S.tab[p] - 1;
            if (memcmp(S.rec(c), buf.data(), RECB) == 0) { id = c; break; }
            p = (p + 1) & S.mask;
        }
        if (id == SIZE_MAX) { printf("%d NOTSTORED V=%d (not found)\n", row, V); continue; }
        vector<size_t> chain;
        for (size_t y = id; y != (size_t)UINT32_MAX; y = S.parent[y]) { chain.push_back(y); if (y == 0) break; }
        reverse(chain.begin(), chain.end());
        if (chain[0] != 0) { printf("%d BROKEN\n", row); continue; }
        string fn = pre + "_row" + to_string(row) + ".path";
        FILE* g = fopen(fn.c_str(), "w");
        for (size_t i = 0; i < chain.size(); i++) {
            int k = S.kind[chain[i]];
            m35::write_poly(g, "step" + to_string(i) + "_" + (k < 0 ? string("start") : string(m35::KNAME[k])),
                            m35::decode(unpack(S.rec(chain[i]))));
        }
        fclose(g);
        int twl;
        m35::canon(m35::decode(unpack(S.rec(id))), &twl);
        printf("%d PATH moves=%zu tw=%d V=%d file=%s\n", row, chain.size() - 1, twl, V, fn.c_str());
    }
    return 0;
}
