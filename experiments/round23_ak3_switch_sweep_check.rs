// Check each signed transport separately, constructing the reverse paths on independently read graphs.
include!("round23_ak3_tripod_check.rs");
fn screened(m:&Marking,g:&Graph,rows:&[RuleId])->Vec<RuleId>{
 if rows.is_empty(){return vec![];}let first=&m.rules[rows[0].0][rows[0].1][0];
 let mut x=[0u16;4];for (i,&(u,_)) in first.iter().enumerate(){x[i]=u as u16;}
 let start=State{pos:x,avoid:4,order:0};
 let mut machine=Next{g,blocked:0,k:first.len(),goal:[u16::MAX;4],seen:HashSet::from([start]),stack:vec![start]};
 let mut reached=HashSet::new();
 while let Some(q)=machine.stack.pop(){reached.insert(q.pos);if machine.seen.len()>150000{return rows.to_vec();}
   for c in 0..4{if c!=q.avoid as usize{machine.choose(q,c,0,&mut [0;4],&mut [0;4],0);}}
 }
 rows.iter().copied().filter(|&(k,j)|m.rules[k][j].iter().all(|mv|{
   let mut v=[0u16;4];for (i,&(u,t)) in mv.iter().enumerate(){assert_eq!(u as u16,x[i]);v[i]=t as u16;}reached.contains(&v)
 })).collect()
}
struct SwitchAudit{
 m:Marking,coh:HashMap<(usize,Move),Q>,root:HashMap<(usize,Vec<usize>),Vec<u64>>,
}
impl SwitchAudit{
 fn evaluate(&mut self,arms:&[Arm],bits:u32)->u32{
    let m=&self.m;let mut empty=m.base.clone();
    if arms.len()==3{let i=empty.len();node(&mut empty,i as i32,0);}
    let root=arms.iter().find(|a|m.comp[a.a]==0);
    let sat:Vec<_>=arms.iter().filter(|a|m.comp[a.a]!=0).collect();
    let mut roots=vec![];
    if let Some(a)=root{
        // At least one move out of H0 is forced. Only its sources matter up to first exit.
        let mut path=m.rules.iter().flatten().next().unwrap()[0].clone();
        for (_,v) in &mut path{*v=m.pieces[1][0];}
        let sets=self.root.entry((a.a,a.p.clone())).or_insert_with(||m.root_sets(a.a,&a.p,&[path]));
        for &s in sets.iter(){roots.extend(a.attach(&empty,&m.root_dfa(s,a.a,a.p[0],true),true));}
    }else{roots.push(empty);}
    let rows:Vec<_>=m.rules.iter().enumerate().filter(|(k,_)|bits>>k&1!=0).flat_map(|(k,rs)|(0..rs.len()).map(move|i|(k,i))).collect();
    let mut answer=0;
    for g in &roots{
        let mut full=g.clone();for a in &sat{full=a.attach(&full,&free(),false).pop().unwrap();}
        let mut groups=BTreeMap::<S,Vec<RuleId>>::new();
        for (k,i) in screened(m,&full,&rows){let key:S=sat.iter().map(|a|{
            let mut union=BTreeSet::new();
            for mv in &m.rules[k][i]{let z=self.coh.entry((a.a,mv.clone())).or_insert_with(||m.cohorts(a.a,&[mv.clone()]).into_iter().flatten().collect());
                union.extend(z.iter().copied());}union.into_iter().collect()
        }).collect();groups.entry(key).or_default().push((k,i));}
        for (key,als) in groups{let wanted=als.iter().fold(0,|s,(k,_)|s|1<<k);
            for short in 0..sat.len(){if wanted&!answer==0{break;}
                if sat.len()==2&&sat[1-short].r.is_none()&&sat[1-short].min()<sat[short].min(){continue;}
                let mut ds=vec![free();sat.len()];let mut live=als.clone();
                for it in 0..6{
                    let j=(short+it)%sat.len();let mut remote=g.clone();let mut stop=0;
                    for (h,b) in sat.iter().enumerate(){if h!=j{
                        if j==short{stop=b.j+1;}
                        let gs=b.attach(&remote,&ds[h],false);if gs.is_empty(){live.clear();break;}remote=gs.into_iter().next().unwrap();
                    }}
                    if live.is_empty(){break;}
                    if !key[j].is_empty(){ds[j]=and(&ds[j],&mandatory(&remote,&key[j],&sat[j].p,stop,0));}
                    let gs=sat[j].attach(&remote,&ds[j],false);
                    if gs.is_empty(){live.clear();break;}
                    live=screened(m,&gs[0],&live);if live.is_empty(){break;}
                }
                for (k,_) in live{answer|=1<<k;}
            }if answer==bits{return bits;}
        }
    }answer
 }
}
#[cfg(not(parallel_audit))]
fn main(){
 let args:Vec<_>=env::args().collect();let mut m=Marking::read(&args[1]);
 if args.len()>2{let dbl=args[2]=="double";let cl=m.comp.clone();for vs in &mut m.rules{
    vs.retain(|r|r.iter().any(|mv|mv.iter().filter(|(_,y)|cl[*y]!=0).count()>1)==dbl);
 }}
 let mut audit=SwitchAudit{m,coh:HashMap::new(),root:HashMap::new()};
 for s in io::stdin().lock().lines(){let s=s.unwrap();let z:Vec<_>=s.split_whitespace().collect();
    let choices=z[0].parse().unwrap();let arms:Vec<_>=z[1..].chunks_exact(4).enumerate().map(|(j,t)|Arm{a:t[0].parse().unwrap(),b:t[1].parse().unwrap(),
        p:letters(t[2]),r:if t[3]=="."{None}else{Some(letters(t[3]))},j}).collect();
    println!("{} {}",audit.evaluate(&arms,choices),z[1..].join(" "));
 }
}
