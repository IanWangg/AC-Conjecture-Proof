#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using namespace std;
using Perm = array<unsigned char, 8>;
int n, G;
vector<Perm> elems;
vector<vector<int>> m;
vector<int> iv;
int word(string w, int a, int b) {
  int z = 0;
  for (char c : w)
    z = m[z][c == 'a' ? a : c == 'A' ? iv[a] : c == 'b' ? b : iv[b]];
  return z;
}
struct Row {
  string x;
  int o, C, E, p;
};
string power(char c, int k) { return string(abs(k), k < 0 ? c ^ 32 : c); }
void setup() {
  Perm id{};
  iota(id.begin(), id.begin() + n, 0);
  map<Perm, int> ix;
  elems.clear();
  do {
    ix[id] = elems.size();
    elems.push_back(id);
  } while (next_permutation(id.begin(), id.begin() + n));
  G = elems.size();
  m.assign(G, vector<int>(G));
  iv.assign(G, 0);
  for (int i = 0; i < G; i++)
    for (int j = 0; j < G; j++) {
      Perm z = elems[0];
      for (int k = 0; k < n; k++)
        z[k] = elems[i][elems[j][k]];
      int v = ix[z];
      m[i][j] = v;
      if (!v)
        iv[i] = j;
    }
}
struct V {
  int u, t, c;
  bool operator<(V y) const { return tie(u, t, c) < tie(y.u, y.t, y.c); }
};
const int mod = 6;
V mul(V a, V b) {
  return {(a.u + b.u) % mod, (a.t + b.t) % mod, (a.c + b.c + a.u * b.t) % mod};
}
V inv(V a) {
  return {(mod - a.u) % mod, (mod - a.t) % mod, (mod - a.c + a.u * a.t) % mod};
}
bool pass(Row const &r, int a, int b) {
  int A =
      count(r.x.begin(), r.x.end(), 'a') - count(r.x.begin(), r.x.end(), 'A');
  int X = word(r.x, a, b),
      Y = word(power('a', r.p) + power('b', r.C) + power('a', r.E - r.p), a, b);
  int P = word(r.o ? "aaBAb" : "AbaBB", a, b),
      Q = word(r.o ? "aaBBAbb" : "AAbaaBB", a, b);
  int l[2] = {b, X}, rr[2] = {iv[a], iv[Y]};
  V tags[2] = {{1, 0, 0}, {0, 1, 0}};
  vector<int> todo{Q};
  vector<bool> seen(G);
  seen[Q] = true;
  vector<V> tr(G);
  set<V> loops;
  for (size_t i = 0; i < todo.size(); i++)
    for (int t = 0; t < 2; t++) {
      int j = todo[i], k = m[l[t]][m[j][rr[t]]];
      auto v = mul(tags[t], tr[j]);
      if (!seen[k]) {
        seen[k] = 1;
        tr[k] = v;
        todo.push_back(k);
      } else
        loops.insert(mul(inv(tr[k]), v));
    }
  if (!seen[P])
    return false;
  auto target = mul(inv(tr[P]), V{0, 0, (mod - A - r.C) % mod});
  V z{};
  if (!(z < target) && !(target < z))
    return true;
  if (loops.count(target))
    return true;
  vector<V> list{z};
  bool test[mod][mod][mod] = {};
  test[0][0][0] = 1;
  for (size_t i = 0; i < list.size(); i++)
    for (auto v : loops) {
      auto k = mul(list[i], v);
      if (k.u == target.u && k.t == target.t && k.c == target.c)
        return true;
      if (!test[k.u][k.t][k.c]) {
        test[k.u][k.t][k.c] = 1;
        list.push_back(k);
      }
    }
  return false;
}
string show(int x) {
  string s;
  for (int i = 0; i < n; i++)
    s += char('0' + elems[x][i]);
  return s;
}
int main(int argc, char **argv) {
  if (argc == 8 && string(argv[1]) == "--one") {
    int d = stoi(argv[2]);
    Row r{argv[4], stoi(argv[3]), stoi(argv[5]), stoi(argv[6]), stoi(argv[7])};
    n = 5;
    setup();
    Perm a{0, 1, 3, 4, 2}, b{1, 2, 0, 3, 4};
    int i = find(elems.begin(), elems.end(), a) - elems.begin(),
        j = find(elems.begin(), elems.end(), b) - elems.begin();
    assert(word(string(d, 'a'), i, j) == 0 && word(string(d, 'b'), i, j) == 0);
    cout << (pass(r, i, j) ? "pass" : "excluded") << "\n";
    return 0;
  }
  vector<Row> rows;
  Row r;
  while (cin >> r.o >> r.x >> r.C >> r.E >> r.p)
    rows.push_back(r);
  for (n = 2; n <= stoi(argv[1]); n++) {
    setup();
    set<pair<int, int>> seen;
    for (int a = 0; a < G; a++) {
      if (word(string(stoi(argv[2]), 'a'), a, 0))
        continue;
      for (int b = 0; b < G; b++) {
        if (word(string(stoi(argv[2]), 'b'), 0, b) || seen.count({a, b}))
          continue;
        for (int g = 0; g < G; g++)
          seen.insert({m[iv[g]][m[a][g]], m[iv[g]][m[b][g]]});
        vector<Row> kept;
        for (auto r : rows) {
          if (pass(r, a, b))
            kept.push_back(r);
          else
            cout << "hit " << r.o << " " << r.x << " " << r.C << " " << r.E
                 << " " << r.p << " " << show(a) << " " << show(b) << "\n";
        }
        rows = move(kept);
        if (rows.empty())
          return 0;
      }
    }
    cerr << n << " " << rows.size() << "\n";
  }
  for (auto r : rows)
    cout << "open " << r.o << " " << r.x << " " << r.C << " " << r.E << " "
         << r.p << "\n";
}
