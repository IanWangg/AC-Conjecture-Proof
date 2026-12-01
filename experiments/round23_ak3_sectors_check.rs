// Independent simultaneous-path audit using lazy breadth-first product components.
use std::{env,fs};
use std::io::{self,BufRead};
type Graph = Vec<[Vec<usize>;4]>;
fn letter(c:&str)->usize {"xXyY".find(c).unwrap()}
fn add(g:&mut Graph,a:usize,j:usize,b:usize){g[a][j].push(b);g[b][j^1].push(a);}
fn blank()->[Vec<usize>;4]{Default::default()}
struct Components<'a>{g:&'a Graph,tag:Vec<usize>}
impl Components<'_>{
 fn connected(&mut self,a:usize,b:usize)->bool{
    if self.tag[a]==0{
        let id=a+1;self.tag[a]=id;let mut todo=vec![a];let n=self.g.len();
        while let Some(pair)=todo.pop(){let x=pair/n;let y=pair%n;
            for c in 0..4{for u in &self.g[x][c]{for v in &self.g[y][c]{
                let k=u*n+v;if self.tag[k]==0{self.tag[k]=id;todo.push(k);}
            }}}
        }
    }
    self.tag[a]==self.tag[b]
 }
}
fn main(){
 let args:Vec<_>=env::args().collect();
 let input=fs::read_to_string(&args[1]).unwrap();
 let mut tok=input.split_whitespace().map(|s|s.parse::<i32>().unwrap());
 let mut num=||tok.next().unwrap();
 let n=num() as usize;let mut base:Graph=vec![blank();n];
 for row in &mut base{for col in row{let v=num();if v>=0{col.push(v as usize);}}}
 let mut trials=Vec::new();
 for _ in 0..num(){let mut choices=Vec::new();
    for _ in 0..num(){let mut tests=Vec::new();
        for _ in 0..num(){let pairs:Vec<_>=(0..num()).map(|_|(num() as usize,num() as usize)).collect();
            for (j,&(a,b)) in pairs.iter().enumerate(){for &(u,v) in &pairs[..j]{tests.push((a,u,b,v));}}
        }
        tests.sort_unstable();tests.dedup();choices.push(tests);
    }trials.push(choices);
 }
 for line in io::stdin().lock().lines(){let line=line.unwrap();
    let row:Vec<_>=line.split_whitespace().collect();
    let mut flags=row[0].parse::<u32>().unwrap();let mut g=base.clone();
    let arms:Vec<_>=row[1..].chunks_exact(4).map(|t|(t[0].parse::<usize>().unwrap(),t[1].parse::<usize>().unwrap(),letter(t[2]),t[3])).collect();
    if arms.iter().any(|(a,b,_,_)|*a==n || *b==n){g.push(blank());}
    for (a,b,c,s) in arms {if s=="."{add(&mut g,a,c,b);}else{
        let t=g.len();g.push(blank());add(&mut g,a,c,t);add(&mut g,b,letter(s),t);add(&mut g,t,0,t);add(&mut g,t,2,t);
    }}
    let n=g.len();let mut comp=Components{g:&g,tag:vec![0;n*n]};
    for (j,choices) in trials.iter().enumerate(){
        if flags&(1<<j)!=0 && !choices.iter().any(|qs|qs.iter().all(|&(a,u,b,v)|comp.connected(a*n+u,b*n+v))){
            flags &= !(1<<j);
        }
    }
    if flags!=0{println!("{} {}",flags,row[1..].join(" "));}
 }
}
