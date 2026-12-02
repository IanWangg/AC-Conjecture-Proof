// Independent Fox census: specialize first, then compare exact signed
// edge multisets. Permutation tests are tabled once per pair of images.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Z = uint64_t;
const string abc = "abAB";
struct Mark {
  vector<vector<int>> m;
  vector<int> iv;
  array<int, 4> marks[2];
  bool pass[120][120]{};
  Mark(vector<int> x, vector<int> y, bool orbit) {
    vector<int> id = x;
    sort(id.begin(), id.end());
    vector<vector<int>> elements;
    map<vector<int>, int> idx;
    do {
      idx[id] = elements.size();
      elements.push_back(id);
    } while (next_permutation(id.begin(), id.end()));
    int n = elements.size();
    m.assign(n, vector<int>(n));
    iv.resize(n);
    for (int i = 0; i < n; i++)
      for (int j = 0; j < n; j++) {
        auto v = elements[j];
        for (auto &k : v)
          k = elements[i][k];
        m[i][j] = idx[v];
        if (!m[i][j])
          iv[i] = j;
      }
    int X = idx[x], Y = idx[y], b = m[iv[X]][m[Y][X]], a = m[iv[X]][m[b][X]];
    marks[0] = {a, b, iv[a], iv[b]};
    marks[1] = {b, Y, iv[b], iv[Y]};
    auto orig = [&](string w) {
      int v = 0;
      for (char t : w) {
        int k = t == 'x' ? X : t == 'X' ? iv[X] : t == 'y' ? Y : iv[Y];
        v = m[v][k];
      }
      return v;
    };
    int B = orig("XXYxyXyxYY"), C = orig("XXYYxyXyyxYY");
    auto atom = [&](int g) { return m[m[g][b]][m[iv[g]][iv[b]]]; };
    for (int i = 0; i < n; i++)
      for (int j = 0; j < n; j++) {
        int l = atom(i), r = atom(j);
        if (!orbit) {
          pass[i][j] = m[l][C] == m[B][r];
          continue;
        }
        vector<pair<int, int>> cols;
        int u = l, v = r;
        do {
          cols.push_back({u, v});
          u = m[b][m[u][iv[b]]];
          v = m[b][m[v][iv[b]]];
        } while (u != l || v != r);
        // Generate the subgroup itself, independently of the orbit-on-C
        // implementation.
        vector<int> q{0};
        vector<bool> seen(n * n);
        seen[0] = true;
        for (size_t k = 0; k < q.size(); k++) {
          int a = q[k] / n, b0 = q[k] % n;
          if (m[a][C] == m[B][b0]) {
            pass[i][j] = true;
            break;
          }
          for (auto [h, g] : cols) {
            int z = m[a][h] * n + m[b0][g];
            if (!seen[z]) {
              seen[z] = true;
              q.push_back(z);
            }
          }
        }
      }
  }
  int ev(string const &w, int side) {
    int r = 0;
    for (char t : w)
      r = m[r][marks[side][abc.find(t)]];
    return r;
  }
};
using Table = unordered_map<string, vector<pair<int, Z>>>;
struct Search {
  int n;
  Mark four{{0, 1, 3, 2}, {1, 2, 0, 3}, false},
      five{{0, 1, 3, 4, 2}, {2, 3, 1, 0, 4}, true};
  Table tab[2];
  Z terms[65], goal[2][2][65]{}, fox = 0, a4 = 0, a5 = 0;
  Search(int N) : n(N) {
    Z t = 173;
    for (auto &z : terms) {
      t ^= t << 13;
      t ^= t >> 7;
      t ^= t << 17;
      z = t;
    }
    auto geometric = [&](int k, int shift) {
      Z h = 0;
      for (int i = min(0, k); i < max(0, k); i++)
        h += (k < 0 ? -1 : 1) * terms[i + shift + 32];
      return h;
    };
    for (int s : {-1, 1})
      for (int i = -n; i <= n; i++) {
        // i is the horizontal endpoint, hence lambda=i on the left, mu=-i on
        // the right.
        goal[0][s > 0][32 + i] = s * terms[32] - geometric(s - i, -1);
        goal[1][s > 0][32 + i] = s * terms[30] - geometric(s + i, 0);
      }
  }
  string exact(string const &w, int side, int s) {
    int i = 0, j = 0;
    map<pair<int, int>, int> h;
    for (char c : w) {
      int e = c < 'a' ? -1 : 1;
      if ((c | 32) == 'a') {
        if (!side)
          h[{i - (e < 0), j}] -= e;
        i += e;
      } else {
        if (side)
          h[{i, j - (e < 0) - 1}] += e;
        j += e;
      }
    }
    if (!side)
      h[{-2, 0}] += s;
    string z;
    for (auto [k, e] : h)
      if (e) {
        z += char(32 + k.first);
        z += char(32 + k.second);
        z += char(32 + e);
      }
    return z;
  }
  void walk(int side, string &w, int i, int j, Z hash) {
    for (int s : {-1, 1})
      if (!(i + j) && hash == goal[side][s > 0][32 + i]) {
        string k = exact(w, side, s);
        int m4 = four.ev(w, side), m5 = five.ev(w, side), m = m4 * 120 + m5;
        if (side) {
          auto &v = tab[s > 0][k];
          auto it = find_if(v.begin(), v.end(),
                            [m](auto &x) { return x.first == m; });
          if (it == v.end())
            v.emplace_back(m, 1);
          else
            it->second++;
        } else {
          auto it = tab[s > 0].find(k);
          if (it != tab[s > 0].end())
            for (auto [g, ct] : it->second) {
              fox += ct;
              if (!four.pass[m4][g / 120])
                continue;
              a4 += ct;
              if (five.pass[m5][g % 120])
                a5 += ct;
            }
        }
      }
    if ((int)w.size() == n)
      return;
    for (char c : abc) {
      if (!w.empty() && (w.back() ^ 32) == c)
        continue;
      int e = c < 'a' ? -1 : 1;
      bool hor = (c | 32) == 'a';
      int x = i + (hor ? e : 0), y = j + (hor ? 0 : e);
      if (abs(x + y) > n - (int)w.size() - 1)
        continue;
      Z h = hash;
      if (hor && !side)
        h += e * terms[j + 32];
      else if (!hor && side)
        h += e * terms[i + 32];
      w += c;
      walk(side, w, x, y, h);
      w.pop_back();
    }
  }
};
int main(int argc, char **argv) {
  if (argc < 2)
    return 2;
  int n = stoi(argv[1]);
  assert(n <= 26);
  Search c(n);
  string w;
  c.walk(1, w, 0, 0, 0);
  c.walk(0, w, 0, 0, 0);
  cout << "{\"limit\":" << n << ",\"fox\":" << c.fox << ",\"four\":" << c.a4
       << ",\"five\":" << c.a5 << "}\n";
}
