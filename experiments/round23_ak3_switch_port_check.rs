// Recompute each collar partition using the deterministic product on ordered starting points.
// Store reachable endpoint multiplicities and combine their possible consumption by dynamic programming.
use std::{io::{self,Read},collections::{HashMap,HashSet}};
type Graph=Vec<[i32;4]>;
type Pt=Vec<usize>;
fn letter(c:u8)->usize{b"xXyY".iter().position(|&v|v==c).unwrap()}
fn ext(g:&mut Graph,mut v:usize,w:&[usize])->usize{for &c in w{let n=g.len();g.push([-1;4]);assert!(g[v][c]<0);g[v][c]=n as i32;g[n][c^1]=v as i32;v=n;}v}
struct Problem{g:Graph,cut:usize,src:Pt,goals:Vec<(Pt,[Option<Vec<u8>>;2])>,cap:Vec<u8>,patterns:Vec<Vec<usize>>,d:usize,counts:Vec<u64>,lens:Vec<u64>}
impl Problem{
 fn check(&self,g:&Graph,ex:&[usize],bits:u32)->u32{
  let mut component=HashMap::<Pt,usize>::new();let mut touches=Vec::new();
  let mut orbit=|seed:&Pt|->usize{
    if let Some(&id)=component.get(seed){return id}
    let id=touches.len();let mut work=vec![seed.clone()];component.insert(seed.clone(),id);let mut hit=false;let mut i=0;
    while i<work.len(){let v=work[i].clone();i+=1;if v.iter().any(|t|ex.contains(t)){hit=true;}
      for c in 0..4{if v.iter().any(|&t|g[t][c]<0){continue}let u:Pt=v.iter().map(|&t|g[t][c] as usize).collect();
        if !component.contains_key(&u){component.insert(u.clone(),id);work.push(u);}}}
    touches.push(hit);id
  };
  let root=orbit(&self.src);let ids:Vec<_>=self.goals.iter().map(|(v,_)|orbit(v)).collect();let mut live:[Vec<&Vec<u8>>;2]=[Vec::new(),Vec::new()];
  for (i,(_,use_)) in self.goals.iter().enumerate(){if root==ids[i]||(touches[root]&&touches[ids[i]]){
    for s in 0..2{if let Some(use_)=&use_[s]{live[s].push(use_);}}}}
  let mut out=0;for (k,p) in self.patterns.iter().enumerate(){if bits&(1<<k)==0{continue}
    let mut caps=HashSet::from([self.cap.clone()]);for &s in p{let mut next=HashSet::new();
      for r in caps{for u in &live[s]{if u.iter().zip(&r).all(|(x,y)|x<=y){let h:Vec<u8>=r.iter().zip(*u).map(|(x,y)|x-y).collect();next.insert(h);}}}
      caps=next;if caps.is_empty(){break}}
    if !caps.is_empty(){out|=1<<k;}}out
 }
 fn spelling(w:&[usize])->String{w.iter().map(|&x|b"xXyY"[x] as char).collect()}
 fn finite(&mut self,a:usize,b:usize,w:Vec<usize>,bits:u32){
  if w.windows(2).any(|z|z[0]^1==z[1]){return}let mut g=self.g.clone();let c=*w.last().unwrap();let v=ext(&mut g,a,&w[..w.len()-1]);assert!(g[v][c]<0&&g[b][c^1]<0);
  g[v][c]=b as i32;g[b][c^1]=v as i32;self.lens[w.len()]+=1;let f=self.check(&g,&[],bits);if f!=0{println!("hit {a} {b} {} {f}",Self::spelling(&w));}
 }
 fn go(&mut self,a:usize,b:usize,p:Vec<usize>,q:Vec<usize>,bits:u32){
  let mut g=self.g.clone();let x=ext(&mut g,a,&p);let y=ext(&mut g,b,&q);self.counts[p.len()]+=1;
  let f=self.check(&g,&[x,y],bits);if f==0{return}
  let r:Vec<_>=q.iter().rev().map(|c|c^1).collect();for t in 0..5{let mut w=p.clone();if t<4{w.push(t)}w.extend(&r);self.finite(a,b,w,f);}
  if p.len()==self.d{println!("open {a} {b} {} {} {f}",Self::spelling(&p),Self::spelling(&q));return}
  for c in 0..4{for h in 0..4{if c^1!=*p.last().unwrap()&&h^1!=*q.last().unwrap(){let mut v=p.clone();let mut w=q.clone();v.push(c);w.push(h);self.go(a,b,v,w,f);}}}
 }
}
fn main(){
 let d:usize=std::env::args().nth(1).unwrap().parse().unwrap();let mut s=String::new();io::stdin().read_to_string(&mut s).unwrap();let mut it=s.split_whitespace();
 macro_rules! num{()=>{it.next().unwrap().parse::<usize>().unwrap()}}
 let n=num!();let cut=num!();let mut g=vec![[-1;4];n];for r in &mut g{for c in r{*c=it.next().unwrap().parse().unwrap();}}
 let mut marks=vec![[[0u8;2];2];n];for _ in 0..num!(){let i=num!();let v=num!();let sg=num!();marks[v][i][sg]+=1;}
 let src:Pt=(0..n).filter(|&v|marks[v][0]!=[0,0]).collect();let tgt:Pt=(0..n).filter(|&v|marks[v][1]!=[0,0]).collect();
 let cap:Vec<_>=tgt.iter().flat_map(|&t|marks[t][1]).collect();let mut choices=vec![Vec::<usize>::new()];for _ in &src{
   let mut z=Vec::new();for a in choices{for j in 0..tgt.len(){if !a.contains(&j){let mut b=a.clone();b.push(j);z.push(b);}}}choices=z;}
 let mut goals=Vec::new();for vs in choices{let mut demand:[Option<Vec<u8>>;2]=[None,None];for sg in 0..2{let mut v=vec![0u8;cap.len()];for (&t,&j) in src.iter().zip(&vs){for k in 0..2{v[2*j+(k^sg)]+=marks[t][0][k];}}
   if v.iter().zip(&cap).all(|(x,y)|x<=y){demand[sg]=Some(v);}}if demand.iter().any(Option::is_some){goals.push((vs.iter().map(|&i|tgt[i]).collect(),demand));}}
 let pats:Vec<Vec<usize>>=(0..num!()).map(|_|it.next().unwrap().bytes().map(|x|(x==b'-') as usize).collect()).collect();let all=(1<<pats.len())-1;
 let mut t=Problem{g,cut,src,goals,cap,patterns:pats,d,counts:vec![0;d+1],lens:vec![0;2*d+2]};
 for a in 0..t.cut{for b in t.cut..n{for c in 0..4{if t.g[a][c]>=0{continue}if t.g[b][c^1]<0{t.finite(a,b,vec![c],all);}
 for e in 0..4{if t.g[b][e]<0{t.go(a,b,vec![c],vec![e],all);}}}}}
 println!("counts {} | {}",t.counts.iter().map(|n|n.to_string()).collect::<Vec<_>>().join(" "),t.lens.iter().map(|n|n.to_string()).collect::<Vec<_>>().join(" "));
}
