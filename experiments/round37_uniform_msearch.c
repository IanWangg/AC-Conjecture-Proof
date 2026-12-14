// Round 37, track uniform: q-window permutation-model search for W2_k (method of research/round-37-uniform.md section 2.1).
// Build: gcc -O2 -o msearch experiments/round37_uniform_msearch.c ; run: ./msearch q d f K1 K2 off1 off2 ... (n = q(k+d)).
// q-window permutation-model search for G_k = <x,y | W2_k>, W2_k = x^k y x^-1 y^-3 x y x^-k y^2.
// Omega = Z/n (n = q(k+d)) + F (f points fixed by x); y = permutation of S = window positions + F.
// usage: msearch q d f K1 K2 off1 off2 ...
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 512
int q, d, f, K[2], noff, off[16], S, n[2], N[2], pos[2][32];
int xk[2][MAXN], xki[2][MAXN], x1[2][MAXN], x1i[2][MAXN], xk1[2][MAXN];
int y[MAXN], yi[MAXN];
int perm[32];
// words as sequences of tokens: 0=x,1=X,2=y,3=Y,4=x^k,5=x^-k,6=x^{k+1}
typedef struct { int len; int t[64]; } word;
word Wrel, Pw[16]; int nP; const char *Pname[16];
static inline int app(int t, int p, int a) {
  switch (t) { case 0: return x1[a][p]; case 1: return x1i[a][p]; case 2: return y[p]; case 3: return yi[p];
    case 4: return xk[a][p]; case 5: return xki[a][p]; default: return xk1[a][p]; }
}
void addx(word *w, int e) { if (e > 0) for (int i=0;i<e;i++) w->t[w->len++] = 0; else for (int i=0;i<-e;i++) w->t[w->len++] = 1; }
void addy(word *w, int e) { if (e > 0) for (int i=0;i<e;i++) w->t[w->len++] = 2; else for (int i=0;i<-e;i++) w->t[w->len++] = 3; }
void tok(word *w, int t) { w->t[w->len++] = t; }
int ctype(word *w, int a, int *out) { // returns number of cycles; out sorted lengths
  static int img[MAXN], seen[MAXN]; int M = N[a];
  for (int p=0;p<M;p++){ int c=p; for (int i=0;i<w->len;i++) c = app(w->t[i], c, a); img[p]=c; seen[p]=0; }
  int nc=0; for (int p=0;p<M;p++) if(!seen[p]){ int l=0,c=p; while(!seen[c]){seen[c]=1;c=img[c];l++;} out[nc++]=l; }
  // sort
  for (int i=1;i<nc;i++){int v=out[i],j=i-1; while(j>=0&&out[j]>v){out[j+1]=out[j];j--;} out[j+1]=v;}
  return nc;
}
int main(int argc, char **argv) {
  q = atoi(argv[1]); d = atoi(argv[2]); f = atoi(argv[3]); K[0] = atoi(argv[4]); K[1] = atoi(argv[5]);
  noff = argc - 6; for (int i=0;i<noff;i++) off[i] = atoi(argv[6+i]);
  S = q*noff + f;
  for (int a=0;a<2;a++) {
    int k = K[a]; n[a] = q*(k+d); N[a] = n[a] + f; int s = n[a]/q, c = 0;
    for (int j=0;j<q;j++) for (int i=0;i<noff;i++) pos[a][c++] = ((j*s + off[i]) % n[a] + n[a]) % n[a];
    for (int i=0;i<f;i++) pos[a][c++] = n[a] + i;
    for (int p=0;p<N[a];p++) {
      if (p < n[a]) { x1[a][p] = (p+1)%n[a]; x1i[a][p] = (p-1+n[a])%n[a]; xk[a][p] = (p+k)%n[a]; xki[a][p] = ((p-k)%n[a]+n[a])%n[a]; xk1[a][p] = (p+k+1)%n[a]; }
      else { x1[a][p]=x1i[a][p]=xk[a][p]=xki[a][p]=xk1[a][p]=p; }
    }
  }
  // relator W2_k = x^k y X YYY x y x^-k yy
  Wrel.len=0; tok(&Wrel,4); addy(&Wrel,1); addx(&Wrel,-1); addy(&Wrel,-3); addx(&Wrel,1); addy(&Wrel,1); tok(&Wrel,5); addy(&Wrel,2);
  // partners: Tp, Tm, P(m,e) for list, Q, Qp
  nP=0;
  Pname[nP]="Tp"; Pw[nP].len=0; tok(&Pw[nP],6); addy(&Pw[nP],1); tok(&Pw[nP],5); addy(&Pw[nP],1); nP++;
  Pname[nP]="Tm"; Pw[nP].len=0; tok(&Pw[nP],6); addy(&Pw[nP],-1); tok(&Pw[nP],5); addy(&Pw[nP],-1); nP++;
  int ms[10]={2,-5,-8,5,-2,5,8,-5,-3,3}, es[10]={1,1,1,1,-1,-1,-1,-1,1,-1};
  static char nm[10][16];
  for (int i=0;i<10;i++){ sprintf(nm[i],"P%d%s",ms[i],es[i]>0?"p":"m"); Pname[nP]=nm[i]; Pw[nP].len=0; tok(&Pw[nP],4); addy(&Pw[nP],es[i]); addx(&Pw[nP],-1); addy(&Pw[nP],ms[i]); tok(&Pw[nP],5); addy(&Pw[nP],es[i]); nP++; }
  Pname[nP]="Q"; Pw[nP].len=0; tok(&Pw[nP],4); addy(&Pw[nP],1); addx(&Pw[nP],-1); addy(&Pw[nP],-1); addx(&Pw[nP],-1); addy(&Pw[nP],3); addx(&Pw[nP],1); addy(&Pw[nP],-1); tok(&Pw[nP],5); addy(&Pw[nP],-1); nP++;
  Pname[nP]="Qp"; Pw[nP].len=0; tok(&Pw[nP],4); addy(&Pw[nP],-1); addx(&Pw[nP],-1); addy(&Pw[nP],1); addx(&Pw[nP],-1); addy(&Pw[nP],-3); addx(&Pw[nP],1); addy(&Pw[nP],1); tok(&Pw[nP],5); addy(&Pw[nP],1); nP++;
  // enumerate permutations of S via lexicographic next_permutation
  for (int i=0;i<S;i++) perm[i]=i;
  long cnt=0, sols=0;
  while (1) {
    cnt++;
    int nontriv=0; for(int i=0;i<S;i++) if(perm[i]!=i){nontriv=1;break;}
    if (nontriv) {
      int ok = 1;
      for (int a=0;a<2 && ok;a++) {
        for (int p=0;p<N[a];p++){ y[p]=p; yi[p]=p; }
        for (int i=0;i<S;i++){ y[pos[a][i]] = pos[a][perm[i]]; yi[pos[a][perm[i]]] = pos[a][i]; }
        // check relator on all points with early exit; check support points first
        for (int i=0;i<S && ok;i++){ int p = pos[a][i]; int c=p; for (int t=0;t<Wrel.len;t++) c=app(Wrel.t[t],c,a); if (c!=p) ok=0; }
        for (int p=0;p<N[a] && ok;p++){ int c=p; for (int t=0;t<Wrel.len;t++) c=app(Wrel.t[t],c,a); if (c!=p) ok=0; }
      }
      if (ok) {
        sols++;
        printf("SOL");
        for (int i=0;i<S;i++) printf(" %d", perm[i]);
        printf("\n");
        for (int a=0;a<2;a++) {
          for (int p=0;p<N[a];p++){ y[p]=p; yi[p]=p; }
          for (int i=0;i<S;i++){ y[pos[a][i]] = pos[a][perm[i]]; yi[pos[a][perm[i]]] = pos[a][i]; }
          printf(" K%d", K[a]);
          for (int w=0;w<nP;w++){ int out[MAXN]; int nc=ctype(&Pw[w],a,out); printf(" %s:", Pname[w]); for(int i=0;i<nc;i++) if(out[i]>1) printf("%d.", out[i]); }
          printf("\n");
        }
      }
    }
    // next permutation
    int i=S-2; while(i>=0 && perm[i]>perm[i+1]) i--; if (i<0) break;
    int j=S-1; while(perm[j]<perm[i]) j--; int t=perm[i];perm[i]=perm[j];perm[j]=t;
    for (int l=i+1,r=S-1;l<r;l++,r--){t=perm[l];perm[l]=perm[r];perm[r]=t;}
  }
  fprintf(stderr, "checked %ld perms, %ld solutions\n", cnt, sols);
  return 0;
}
