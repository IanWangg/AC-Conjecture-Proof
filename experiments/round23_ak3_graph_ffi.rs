// Directed annotated automata from the independent Python intersection builder.
include!("round23_ak3_tracks_check.rs");
#[no_mangle]
pub unsafe extern "C" fn verify_graph(ptr:*const i32,n:usize)->u32{
    let mut it=std::slice::from_raw_parts(ptr,n).iter().copied();
    let mut read=||it.next().expect("truncated graph");
    let size=read();let blocked=read() as u32;let mut g=Graph::new();
    for _ in 0..size{
        let id=read();let who=read() as i8;let at=node(&mut g,id,who);
        for c in 0..4{for _ in 0..read(){g[at].2[c].push((read() as usize,read() as i8));}}
    }
    let mut qs=Vec::new();for _ in 0..read(){let mut q=Move::new();for _ in 0..read(){q.push((read() as usize,read() as usize));}qs.push(q);}
    let mut memo=vec![None;qs.len()];let mut bits=0;
    for j in 0..read(){for _ in 0..read(){let mut ok=bits&(1<<j)==0;for _ in 0..read(){
        let k=read() as usize;if ok{ok=*memo[k].get_or_insert_with(||reach_with(&g,&qs[k],blocked));}}
        if ok{bits|=1<<j;}
    }}assert!(it.next().is_none());bits
}
