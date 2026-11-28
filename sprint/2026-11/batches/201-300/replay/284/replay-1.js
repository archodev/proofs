function game(n,orient){
 let N=n*n,dirs=[],di=new Map,arcs=[];
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 for(let a=0;a<N;a++)for(let b=0;b<N;b++)if(a!==b){
  let dx=b%n-a%n,dy=(b/n|0)-(a/n|0),t=gcd(dx,dy);
  let vx=dx/t,vy=dy/t;
  if(!orient&&(vy<0||(!vy&&vx<0))){vx=-vx;vy=-vy;}
  let p=vx+','+vy;if(!di.has(p)){di.set(p,dirs.length);dirs.push([vx,vy]);}
  let d=di.get(p),m=0n, pts=[];for(let j=1;j<t;j++){const x=a+j*(dx/t+n*dy/t);m|=1n<<BigInt(x);pts.push(x);}
  arcs.push({a,b,d,p,mask:m,pts,t});
 }
 return {N,n,dirs,arcs};
}


function solve5(n,orient,K,doAll=false){
 const {N,arcs,dirs}=game(n,orient),ALL=(1<<N)-1;
 const to=Array.from({length:N},()=>[]),from=to.map(()=>[]),cover=to.map(()=>[]);
 const fr=arcs.map(e=>({...e,am:1<<e.a,bm:1<<e.b,dm:1n<<BigInt(e.d),M:Number(e.mask)}));
 for(let e of fr){from[e.a].push(e);to[e.b].push(e);for(let j of e.pts)cover[j].push(e);}
 const count=(x)=>{let k=0;while(x){x&=x-1;k++;}return k;};
 const bpos=[...Array(n-2)].map((_,i)=>i+1);
 const rows=[bpos,bpos.map(x=>x+n*(n-1))],cols=[bpos.map(x=>x*n),bpos.map(x=>x*n+n-1)];
 const inner=[];for(let i=1;i<n-1;i++)for(let j=1;j<n-1;j++)inner.push(i*n+j);
 let corner=1|(1<<(n-1))|(1<<(n*(n-1)))|(1<<(N-1));
 function pair([A,B]){
  const bs=[];
  for(let i=0;i<(1<<(2*n-4));i++){
   let z=0,p=0,k=0;
   for(let j=0;j<2*n-4;j++){
    if(j===n-2)p=0;
    let b=i>>j&1;
    if(b){k++;if(!p)z++;}
    p=b;
   }
   if(z>(orient?2:1))continue;
   let mask=0,j=0;for(let x of [...A,...B]){if(i>>j++&1)mask|=1<<x;}
   bs.push([mask,k]);
  }
  return bs;
 }
 const RR=pair(rows),CC=pair(cols),innerBy=Array.from({length:inner.length+1},()=>[]);
 for(let m=0;m<(1<<inner.length);m++){let x=0;for(let i=0;i<inner.length;i++)if(m>>i&1)x|=1<<inner[i];innerBy[count(m)].push(x);}
 let calls=0, boards=0,quick=0, found=[];
 function trial(off){
  boards++;
  let L=ALL^off, obs=[], U=off,nL=0;
  const admiss=e=>(e.am&L)&&(e.bm&L)&&!(e.M&L);
  for(let z=off;z;z&=z-1){
   let i=31-Math.clz32(z&-z);
   let cs=cover[i].filter(admiss);
   if(!cs.length)return;
   obs.push([i,cs]);
  }
  quick++;
  // Data for closure; initialized only once a large-arc selection covers the board.
  let out=null,inn=null;
  function vfrom(x){
   if(!out){
    out=from.map(es=>es.filter(admiss));inn=to.map(es=>es.filter(admiss));
   }
   return (x>=0)?out[x]:inn[~x];
  }
  const sol=[];
  const M=[];
  for(let x=L;x;x&=x-1)M.push(31-Math.clz32(x&-x));
  function rec(C,S,T,D){
   calls++;
   let choices=null;
   if((off^C)!==0){
    for(let [i,B] of obs)if(!(C&(1<<i))){
     let list=[];
     for(let e of B)if(!(S&e.am)&&!(T&e.bm)&&!(D&e.dm))list.push(e);
     if(!list.length)return false;
     if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
    }
   }else{
    if(S===L&&T===L)return true;
    for(let i of M){
     if(!(S&(1<<i))){
      let list=[];for(let e of vfrom(i))if(!(T&e.bm)&&!(D&e.dm))list.push(e);
      if(!list.length)return false;
      if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
     }
     if(!(T&(1<<i))){
      let list=[];for(let e of vfrom(~i))if(!(S&e.am)&&!(D&e.dm))list.push(e);
      if(!list.length)return false;
      if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
     }
    }
   }
   for(let e of choices){sol.push(e);if(rec(C|e.M,S|e.am,T|e.bm,D|e.dm))return true;sol.pop();}
   return false;
  }
  if(rec(0,0,0,0n)){found=sol.map(e=>[e.a,e.b,e.p,e.pts]);return found;}
 }
 for(let [r,cr] of RR)for(let [c,cc] of CC){
   let need=N-K-cr-cc, Q=innerBy[need];if(!Q)continue;
   for(let in0 of Q){
    let off=r|c|in0;
    let a=trial(off);if(a&&!doAll)return {n,orient,K,found:a,boards,quick,calls};
   }
 }
 return {n,orient,K,found,boards,quick,calls};
}


function solveB(n,orient,K,doAll=false){
 const {N,arcs,dirs}=game(n,orient),ALL=(1n<<BigInt(N))-1n, one=(x)=>1n<<BigInt(x), index=(z)=>{let x=Number(z&-z);return x>=2**32?32+(31-Math.clz32(x/2**32)):31-Math.clz32(x);};
 const to=Array.from({length:N},()=>[]),from=to.map(()=>[]),cover=to.map(()=>[]);
 const fr=arcs.map(e=>({...e,am:one(e.a),bm:one(e.b),dm:1n<<BigInt(e.d),M:e.mask}));
 for(let e of fr){from[e.a].push(e);to[e.b].push(e);for(let j of e.pts)cover[j].push(e);}
 const count=(x)=>{let k=0;while(x){x&=x-1;k++;}return k;};
 const bpos=[...Array(n-2)].map((_,i)=>i+1);
 const rows=[bpos,bpos.map(x=>x+n*(n-1))],cols=[bpos.map(x=>x*n),bpos.map(x=>x*n+n-1)];
 const inner=[];for(let i=1;i<n-1;i++)for(let j=1;j<n-1;j++)inner.push(i*n+j);
 
 function pair([A,B]){
  const bs=[];
  for(let i=0;i<(1<<(2*n-4));i++){
   let z=0,p=0,k=0;
   for(let j=0;j<2*n-4;j++){
    if(j===n-2)p=0;
    let b=i>>j&1;
    if(b){k++;if(!p)z++;}
    p=b;
   }
   if(z>(orient?2:1))continue;
   let mask=0n,j=0;for(let x of [...A,...B]){if(i>>j++&1)mask|=one(x);}
   bs.push([mask,k]);
  }
  return bs;
 }
 const RR=pair(rows),CC=pair(cols),innerBy=Array.from({length:inner.length+1},()=>[]);
 for(let m=0;m<(1<<inner.length);m++){let x=0n;for(let i=0;i<inner.length;i++)if(m>>i&1)x|=one(inner[i]);innerBy[count(m)].push(x);}
 let calls=0, boards=0,quick=0, found=[];
 function trial(off){
  boards++;
  let L=ALL^off, obs=[], U=off,nL=0;
  const admiss=e=>(e.am&L)&&(e.bm&L)&&!(e.M&L);
  for(let z=off;z;z&=z-1n){
   let i=index(z);
   let cs=cover[i].filter(admiss);
   if(!cs.length)return;
   obs.push([i,cs]);
  }
  quick++;
  // Data for closure; initialized only once a large-arc selection covers the board.
  let out=null,inn=null;
  function vfrom(x){
   if(!out){
    out=from.map(es=>es.filter(admiss));inn=to.map(es=>es.filter(admiss));
   }
   return (x>=0)?out[x]:inn[~x];
  }
  const sol=[];
  const M=[];
  for(let x=L;x;x&=x-1n)M.push(index(x));
  function rec(C,S,T,D){
   calls++;
   let choices=null;
   if((off^C)!==0n){
    for(let [i,B] of obs)if(!(C&one(i))){
     let list=[];
     for(let e of B)if(!(S&e.am)&&!(T&e.bm)&&!(D&e.dm))list.push(e);
     if(!list.length)return false;
     if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
    }
   }else{
    if(S===L&&T===L)return true;
    for(let i of M){
     if(!(S&one(i))){
      let list=[];for(let e of vfrom(i))if(!(T&e.bm)&&!(D&e.dm))list.push(e);
      if(!list.length)return false;
      if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
     }
     if(!(T&one(i))){
      let list=[];for(let e of vfrom(~i))if(!(S&e.am)&&!(D&e.dm))list.push(e);
      if(!list.length)return false;
      if(!choices||list.length<choices.length){choices=list;if(list.length===1)break;}
     }
    }
   }
   for(let e of choices){sol.push(e);if(rec(C|e.M,S|e.am,T|e.bm,D|e.dm))return true;sol.pop();}
   return false;
  }
  if(rec(0n,0n,0n,0n)){found=sol.map(e=>[e.a,e.b,e.p,e.pts]);return found;}
 }
 for(let [r,cr] of RR)for(let [c,cc] of CC){
   let need=N-K-cr-cc, Q=innerBy[need];if(!Q)continue;
   for(let in0 of Q){
    let off=r|c|in0;
    let a=trial(off);if(a&&!doAll)return {n,orient,K,found:a,boards,quick,calls};
   }
 }
 return {n,orient,K,found,boards,quick,calls};
}

for (const n of [2,3,4,5,6]) for (const orient of [true,false]) {
 for (let k=4;k<=n*n;k++) {
  const r=n<=5?solve5(n,orient,k):solveB(n,orient,k);
  console.log(JSON.stringify(r));
  if(r.found.length)break;
 }
}
// Optional larger replay: solveB(6, true, k) and solveB(6, false, k).
