// Independent construction of the two identical prefix paths and the excess suffix.
include!("round23_ak3_switch_sweep_check.rs");
fn alias_steps(g:&Graph,old:State,c:usize)->Vec<State>{
 fn choose(g:&Graph,old:State,c:usize,at:usize,v:&mut [u16;4],tr:&mut [i8;3],ord:u16,out:&mut Vec<State>){
    if at==3{out.push(State{pos:*v,avoid:(c^1) as u8,order:ord});return;}
    let u=old.pos[at] as usize;
    for &(t,k) in &g[u].2[c]{
        let mut b=ord;let mut good=true;
        for h in 0..at{
            let s=v[h] as usize;let j=tr[h];
            if g[t].0>=0&&g[t].0==g[s].0{good=false;break;}
            if k==0||j==0||!(k.abs()==j.abs()||(k.abs()<=2&&j.abs()<=2)){continue;}
            if k.signum()!=j.signum(){good=false;break;}
            let a=g[u].1!=0;let a2=g[old.pos[h] as usize].1!=0;
            let ij=1u16<<(4*at+h);let ji=1u16<<(4*h+at);
            let older=a&&(!a2||old.order&ij!=0);let older2=a2&&(!a||old.order&ji!=0);
            if (g[t].1==0&&g[s].1!=0&&!older)||(g[s].1==0&&g[t].1!=0&&!older2){good=false;break;}
            if g[t].1!=0&&g[s].1!=0{if older{b|=ij;}if older2{b|=ji;}}
        }
        if good{v[at]=t as u16;tr[at]=k;choose(g,old,c,at+1,v,tr,b,out);}
    }
 }
 let mut o=vec![];choose(g,old,c,0,&mut [0;4],&mut [0;3],0,&mut o);o
}
type Row=([usize;3],u32);
struct Joint{m:Marking,source:[u16;4],targets:Vec<[u16;4]>,rows:Vec<Row>}
impl Joint{
 fn from(m:Marking)->Self{
    let mut targets=vec![];let mut indexed=HashMap::new();let mut rows=vec![];let mut src=[0;4];
    for (k,rs) in m.rules.iter().enumerate(){for r in rs{
        let mut ids=[0;3];let mut double=false;
        for (j,mv) in r.iter().enumerate(){let mut v=[0u16;4];for (i,&(a,b)) in mv.iter().enumerate(){v[i]=b as u16;src[i]=a as u16;}
            double|=mv.iter().filter(|(_,b)|m.comp[*b]!=0).count()==2;
            ids[j]=*indexed.entry(v).or_insert_with(||{targets.push(v);targets.len()-1});}
        if double{rows.push((ids,1<<k));}
    }}
    Self{m,source:src,targets,rows}
 }
 fn accessible(&self,g:&Graph,opts:&[Row],bits:u32)->Vec<Row>{
    let init=State{pos:self.source,avoid:4,order:0};let mut stack=vec![init];let mut seen=HashSet::from([init]);let mut loc=HashSet::new();
    while let Some(s)=stack.pop(){loc.insert(s.pos);if seen.len()>150000{return opts.to_vec();}
        for c in 0..4{if c!=s.avoid as usize{for a in alias_steps(g,s,c){if seen.insert(a){stack.push(a);}}}}
    }
    let yes:Vec<_>=self.targets.iter().map(|v|loc.contains(v)).collect();
    opts.iter().copied().filter(|(r,k)|k&bits!=0&&r.iter().all(|&i|yes[i])).collect()
 }
 fn phase(&self,port:usize,ys:&[u16;4])->Option<Q>{
    let m=&self.m;let v=ys[..3].iter().map(|&u|u as usize).find(|&u|m.comp[u]==m.comp[port])?;
    let start:Q=ys[..3].iter().map(|&u|u as usize).filter(|&u|m.comp[u]==0).collect();
    let mut at=v;let mut last=4;let mut pts=start.clone();let mut answer=None;
    loop{if at==port{answer=Some(pts.clone());}let c=(0..4).find(|&k|k!=last&&m.next(at,k).is_some()).unwrap();
        at=m.next(at,c).unwrap();last=c^1;pts=pts.iter().map(|&u|m.next(u,c).unwrap()).collect();if at==v{break;}}
    assert_eq!(pts,start);answer
 }
 fn test(&self,ar:&[Arm],bits:u32)->u32{
    let m=&self.m;let root=ar.iter().find(|a|m.comp[a.a]==0);
    let mut sat:Vec<_>=ar.iter().filter(|a|m.comp[a.a]!=0).cloned().collect();
    if sat.len()!=2||sat.iter().any(|a|a.r.is_none())||sat[0].p.len()!=sat[1].p.len(){return bits;}
    if sat[0].p!=sat[1].p{return 0;}
    // Check that the outward first letter is available at the same phase in both V circles.
    let circ1=&m.pieces[m.comp[sat[0].a]];let circ2=&m.pieces[m.comp[sat[1].a]];
    let pair=self.targets.iter().find_map(|y|{
        let a=y[..3].iter().map(|&v|v as usize).find(|v|circ1.contains(v))?;
        let b=y[..3].iter().map(|&v|v as usize).find(|v|circ2.contains(v))?;Some((a,b))}).unwrap();
    let mut image=HashMap::from([(pair.0,pair.1)]);let mut q=vec![pair.0];let mut i=0;
    while i<q.len(){let v=q[i];let w=image[&v];for c in 0..4{if let Some(u)=m.next(v,c){let h=m.next(w,c).unwrap();
        if let Some(p)=image.insert(u,h){assert_eq!(p,h);}else{q.push(u);}}}i+=1;}
    if image[&sat[0].a]!=sat[1].a{return 0;}
    let mut seed=m.base.clone();if root.is_some(){let u=seed.len();node(&mut seed,u as i32,0);}
    let split=seed.len();node(&mut seed,split as i32,0);let mut roots=vec![];
    if let Some(a)=root{
        if a.r.is_none(){let mut v=a.a;for (j,&c) in a.p.iter().enumerate(){let u=if j+1==a.p.len(){a.b}else{let u=seed.len();node(&mut seed,u as i32,0);u};
            seed[v].2[c].push((u,0));seed[u].2[c^1].push((v,0));v=u;}roots.push(seed);
        }else{let mv:Move=self.source[..3].iter().map(|&v|(v as usize,m.pieces[1][0])).collect();
            let mut rr=a.clone();rr.j=2;
            for s in m.root_sets(a.a,&a.p,&[mv]){roots.extend(rr.attach(&seed,&m.root_dfa(s,a.a,a.p[0],true),true));}}
    }else{roots.push(seed);}
    let groups:Vec<_>=self.targets.iter().map(|v|{
        let p:Vec<_>=sat.iter().filter_map(|a|self.phase(a.a,v)).collect();
        let both=p.len()==2;let mut all:Q=p.into_iter().flatten().collect();all.sort();all.dedup();(all,both)
    }).collect();
    let mut out=0;
    for _ in 0..2{sat.reverse();let (small,big)=(&sat[0],&sat[1]);let end=big.r.as_ref().unwrap();let se=small.r.as_ref().unwrap();
        // Enumerate every possible overlap of the known terminal collar with S and T.
        let mut alternatives=vec![];
        for k in 0..=end.len(){
            let tail=reverse(&end[..k]);if !tail.is_empty()&&tail[0]==se[0]{continue;}
            let suf=&end[k..];if !suf.starts_with(se)&&!se.starts_with(suf){continue;}
            if k==0&&small.b==big.b{continue;}let p=if suf.len()>se.len(){suf.to_vec()}else{se.clone()};
            alternatives.push((p,tail,None));
        }
        let hub=root.map(|a|a.r.clone().unwrap_or_else(||reverse(&a.p)));
        if let Some(ref collar)=hub{
            alternatives.retain(|(_,t,_)|t.starts_with(collar)||collar.starts_with(t));
            if collar[0]!=se[0]{
                for gap in 1..collar.len(){let mut a=collar[..gap].to_vec();a.extend(reverse(end));
                    if a.starts_with(collar)||collar.starts_with(&a){alternatives.push((se.clone(),a,None));}}
                alternatives.push((se.clone(),collar.clone(),Some(end.clone())));
            }
        }else{for c in 0..4{if c!=se[0]{alternatives.push((se.clone(),vec![c],Some(end.clone())));}}}
        for (q,t,u) in alternatives{let empty=t.is_empty();let tail=Arm{a:split,b:big.b,p:t,r:u,j:3};
            let s1=Arm{j:0,r:Some(q.clone()),..small.clone()};
            let s2=Arm{j:1,b:if empty{big.b}else{split},p:s1.p.clone(),r:Some(q),..big.clone()};
            for rootg in &roots{
                let other=if empty{rootg.clone()}else{tail.attach(rootg,&free(),false).pop().unwrap()};
                let ambient=s2.attach(&s1.attach(&other,&free(),false)[0],&free(),false).pop().unwrap();
                let possible=self.accessible(&ambient,&self.rows,bits&!out);
                let mut sets=BTreeMap::<(Q,Q),Vec<Row>>::new();
                for row in possible{let mut all=BTreeSet::new();let mut both=BTreeSet::new();
                    for k in row.0{let (v,b)=&groups[k];all.extend(v);if *b{both.extend(v);}}
                    sets.entry((all.into_iter().copied().collect(),both.into_iter().copied().collect())).or_default().push(row);}
                for ((all,core),rs) in sets{
                    let read=mandatory(&other,&all,&s1.p,0,0);let gs=s1.attach(&other,&read,false);if gs.is_empty(){continue;}
                    let gs=s2.attach(&gs[0],&read,false);if gs.is_empty(){continue;}let rows=self.accessible(&gs[0],&rs,bits&!out);
                    if rows.is_empty(){continue;}
                    // Each state is the set of simultaneous endpoints of one word
                    // in the literal cores with the possibly nondeterministic root arm.
                    let start=vec![core];let mut states=vec![start.clone()];let mut map=HashMap::from([(start,0i32)]);let mut dfa=vec![];let mut i=0;
                    let mut overflow=false;
                    while i<states.len()&&!overflow{let mut tr=[-1;4];for c in 0..4{
                        let mut next=BTreeSet::new();
                        for q in &states[i]{let mut tuples=vec![vec![]];
                            for &v in q{tuples=tuples.into_iter().flat_map(|old|rootg[v].2[c].iter().map(move|&(t,_)|{
                                let mut step=old.clone();step.push(t);step})).collect();if tuples.len()>2000{overflow=true;break;}}
                            next.extend(tuples);if next.len()>2500{overflow=true;break;}
                        }
                        if overflow{break;}
                        if !next.is_empty(){let q:Vec<Q>=next.into_iter().collect();tr[c]=*map.entry(q.clone()).or_insert_with(||{states.push(q);(states.len()-1) as i32});}
                    }dfa.push(tr);i+=1;if states.len()>2500{overflow=true;}}
                    if overflow{for (_,k) in rows{out|=k;}continue;}
                    for (j,points) in states.iter().enumerate(){
                        let gs=s1.attach_final(rootg,&dfa,false,Some(j));if gs.is_empty(){continue;}
                        let gs=s2.attach_final(&gs[0],&dfa,false,Some(j));if gs.is_empty(){continue;}
                        for ends in points{let g=if empty{gs[0].clone()}else{let mut e=ends.clone();e.push(s1.b);e.sort();e.dedup();
                            let d=mandatory(&gs[0],&e,&tail.p,0,0);let joined=tail.attach(&gs[0],&d,false);
                            if joined.is_empty(){continue;}joined.into_iter().next().unwrap()};
                        for (_,k) in self.accessible(&g,&rows,bits&!out){out|=k;}if out==bits{return bits;}if empty{break;}
                    }}
                }
            }
        }
    }out
 }
}
fn main(){
 let args:Vec<_>=env::args().collect();let a=Joint::from(Marking::read(&args[1]));
 for s in io::stdin().lock().lines(){let s=s.unwrap();let z:Vec<_>=s.split_whitespace().collect();
 let arms:Vec<_>=z[1..].chunks_exact(4).enumerate().map(|(j,t)|Arm{a:t[0].parse().unwrap(),b:t[1].parse().unwrap(),
    p:letters(t[2]),r:if t[3]=="."{None}else{Some(letters(t[3]))},j}).collect();
 println!("{} {}",a.test(&arms,z[0].parse().unwrap()),z[1..].join(" "));}
}
