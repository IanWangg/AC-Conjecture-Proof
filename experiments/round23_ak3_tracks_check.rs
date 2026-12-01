// Audit reduced simultaneous lifts with a pairwise precedence bit for each occupied interval.
use std::{env,fs,io::{self,BufRead},collections::{HashMap,HashSet}};
type Vertex = (i32,i8,[Vec<(usize,i8)>;4]);
type Graph = Vec<Vertex>;
type Move = Vec<(usize,usize)>;
fn node(g:&mut Graph, physical:i32, arm:i8)->usize{g.push((physical,arm,Default::default()));g.len()-1}
fn letters(w:&str)->Vec<usize>{w.chars().map(|c|"xXyY".find(c).unwrap()).collect()}
fn reverse(v:&[usize])->Vec<usize>{v.iter().rev().map(|x|x^1).collect()}
fn graph(base:&Graph,row:&[&str])->Graph{
    let mut g=base.clone();
    if row.chunks_exact(4).any(|s|s[..2].iter().any(|v|v.parse::<usize>().unwrap()==base.len())){node(&mut g,base.len() as i32,0);}
    let mut unique=g.len() as i32;
    for (i,v) in row.chunks_exact(4).enumerate(){
        let a=v[0].parse::<usize>().unwrap();let b=v[1].parse::<usize>().unwrap();
        let left=letters(v[2]);let fixed=v[3]==".";
        let right=if fixed{Vec::new()}else{letters(v[3])};
        let mut names=HashMap::new();
        for orientation in [1i8,-1i8]{
            let arm=orientation*(i as i8+1);let (start,end)=if arm>0{(a,b)}else{(b,a)};
            let (p,q)=if arm>0{(left.clone(),reverse(&right))}else if fixed{(reverse(&left),Vec::new())}else{(right.clone(),reverse(&left))};
            let mut at=start;
            for (j,&c) in p.iter().chain(q.iter()).enumerate(){
                let dst=if j+1==p.len()+q.len(){end}else{
                    let key=if fixed{(0,if arm>0{j+1}else{p.len()-j-1})}
                        else if j+1<=p.len(){(orientation,j+1)}else{(-orientation,p.len()+q.len()-j-1)};
                    let id=if !fixed && j+1==p.len(){-1}else{*names.entry(key).or_insert_with(||{unique+=1;unique})};
                    node(&mut g,id,arm)
                };
                g[at].2[c].push((dst,arm));at=dst;
                if !fixed && j+1==p.len(){for ch in 0..4{g[at].2[ch].push((at,arm));}}
            }
        }
    }
    g
}
#[derive(Eq,Hash,PartialEq,Clone,Copy)]
struct State{pos:[u16;4], avoid:u8, order:u16}
struct Next<'a>{g:&'a Graph, blocked:u32,k:usize, goal:[u16;4], seen:HashSet<State>,stack:Vec<State>}
impl Next<'_>{
 fn choose(&mut self,old:State,c:usize,j:usize,new:&mut [u16;4],keys:&mut [i8;4],mask:u16)->bool{
    if j==self.k{
        if *new==self.goal{return true;}
        let s=State{pos:*new,avoid:(c^1) as u8,order:mask};
        if self.seen.insert(s){self.stack.push(s);}return false;
    }
    let from=old.pos[j] as usize;
    for &(v,k) in &self.g[from].2[c]{
        let mut ok=true;let mut bits=mask;
        for h in 0..j{
            let t=new[h] as usize;
            if self.g[t].0>=0 && self.g[v].0==self.g[t].0{ok=false;break;}
            if k==0 || keys[h].abs()!=k.abs(){continue;}
            if k!=keys[h] || self.blocked & (1u32<<(k.abs()-1)) !=0 {ok=false;break;}
            let flag=1<<(4*h+j);
            let h_older=if self.g[from].1==0{true}else if self.g[old.pos[h] as usize].1==0{false}else{old.order&flag!=0};
            let early=if h_older{t}else{v};let late=if h_older{v}else{t};
            if self.g[early].1!=0 && self.g[late].1==0{ok=false;break;}
            if self.g[early].1!=0 && self.g[late].1!=0 && h_older{bits|=flag;}
        }
        if ok{new[j]=v as u16;keys[j]=k;if self.choose(old,c,j+1,new,keys,bits){return true;}}
    }false
 }
}
fn reach(g:&Graph,m:&Move)->bool{reach_with(g,m,0)}
fn reach_with(g:&Graph,m:&Move,blocked:u32)->bool{
    assert!(g.len()<65536 && m.len()<=4);let mut a=[0;4];let mut b=[0;4];
    for (i,&(x,y)) in m.iter().enumerate(){a[i]=x as u16;b[i]=y as u16;}
    if a==b{return true;}
    let s=State{pos:a,avoid:4,order:0};let mut f=Next{g,blocked,k:m.len(),goal:b,seen:HashSet::from([s]),stack:vec![s]};
    while let Some(old)=f.stack.pop(){for c in 0..4{if c!=old.avoid as usize && f.choose(old,c,0,&mut [0;4],&mut [0;4],0){return true;}}}false
}
#[cfg(not(extended_audit))]
fn main(){
    let args:Vec<_>=env::args().collect();let src=fs::read_to_string(&args[1]).unwrap();let cap=args[2].parse::<u32>().unwrap();
    let mut it=src.split_whitespace().map(|s|s.parse::<i32>().unwrap());let mut read=||it.next().unwrap();
    let n=read() as usize;let mut base=Graph::new();for i in 0..n{node(&mut base,i as i32,0);for c in 0..4{let v=read();if v>=0{base[i].2[c].push((v as usize,0));}}}
    let mut trials=vec![];let mut ids=HashMap::new();let mut queries=vec![];
    for _ in 0..read(){let mut alts=vec![];
        for _ in 0..read(){let mut needs=vec![];
            for _ in 0..read(){let a:Move=(0..read()).map(|_|(read() as usize,read() as usize)).collect();
                for mask in 0u32..(1<<a.len()){
                    if mask.count_ones()<2 || mask.count_ones()>cap{continue;}
                    let mut key:Move=(0..a.len()).filter(|&i|mask&(1<<i)!=0).map(|i|a[i]).collect();key.sort_unstable();
                    let k=*ids.entry(key.clone()).or_insert_with(||{queries.push(key);queries.len()-1});needs.push(k);
                }
            }
            needs.sort_by_key(|&k|(queries[k].len(),k));needs.dedup();alts.push(needs);
        }trials.push(alts);
    }
    for line in io::stdin().lock().lines(){let line=line.unwrap();let r:Vec<_>=line.split_whitespace().collect();let g=graph(&base,&r[1..]);
        let mut ans=r[0].parse::<u32>().unwrap();let mut cache=vec![None;queries.len()];
        for (i,alts) in trials.iter().enumerate(){
            if ans>>i&1!=0 && !alts.iter().any(|ls|ls.iter().all(|&j|*cache[j].get_or_insert_with(||reach(&g,&queries[j])))){ans^=1<<i;}
        }
        println!("{} {}",ans,r[1..].join(" "));
    }
}
