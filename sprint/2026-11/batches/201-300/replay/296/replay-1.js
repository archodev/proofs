function enumerate(r,cyclic,nmax) {
  // State: [seenEndpoints, components, rememberedCuts].
  const initial=[0,[],[[0,[],0]]], cache=new Map(), states=new Map([[JSON.stringify(initial),initial]]);
  function next(key){
    if(cache.has(key))return cache.get(key);
    const [h,comps,hist]=states.get(key);
    let p=[],q=[],a=0;
    for(let j=0;j<comps.length;j++){
      let [l,u]=comps[j];
      if(l>=0){q.push([j,l]);a++}if(u>=0){p.push([j,u]);a++}
    }
    function options(arr,startStop){return [...arr,[-1,-1],...(startStop?[[-2,-2]]:[])]}
    let pre=options(p,false),suc=options(q,!cyclic&&h<2);
    if(!cyclic&&h===0){pre=[[-2,-2]];suc=[[-1,-1]]}
    let result=[];
    for(const [i,u]of pre)for(const [j,v]of suc){
      let cycle=i>=0&&i===j;
      if(cycle&&(!cyclic||comps.length!==1))continue;
      let nh=cyclic?0:(h===0?1:h+(j===-2));
      let nc=comps.filter((_,k)=>k!==i&&k!==j);
      let ns=a,terminal=false;
      if(cycle)terminal=true;
      else {
        let l=i>=0?comps[i][0]:i===-1?ns++:-1;
        let z=j>=0?comps[j][1]:j===-1?ns++:-1;
        if(l<0&&z<0){if(nc.length)continue;terminal=true}
        else nc.push([l,z])
      }
      let b=[],ren=new Map();
      for(let s=0;s<ns;s++)if(s!==u&&s!==v){ren.set(s,b.length);b.push(s);}
      if(b.length>2*r)continue;
      let memo=new Map(),good=true;
      function remember(old,nm,w){
        const mk=old+"|"+nm.join(",");
        if((memo.get(mk)?.[2]??-1)<w)memo.set(mk,[old,nm,w]);
      }
      for(const [old,m,w]of hist) {
        let nm=m.filter(t=>ren.has(t)).map(t=>ren.get(t));
        let d=nh-old;
        const endpointCost=cyclic?0:Math.max(d,2-d);
        if(w+b.length-2*nm.length+endpointCost>2*r){good=false;break}
        remember(old,nm,w);
      }
      if(!good)continue;
      if(terminal){result.push(null);continue}
      remember(nh,b.map((_,i)=>i),b.length);
      nc=nc.map(([l,z])=>[l<0?-1:ren.get(l),z<0?-1:ren.get(z)]).sort((x,y)=>x[0]-y[0]||x[1]-y[1]);
      let hm=[...memo.keys()].sort().map(k=>memo.get(k));
      let st=[nh,nc,hm], sk=JSON.stringify(st);
      if(!states.has(sk))states.set(sk,st);
      result.push(sk);
    }
    cache.set(key,result);return result;
  }
  if(r<1)return {seq:Array.from({length:nmax},(_,i)=>r===0&&cyclic&&i===0?1n:0n),states,cache};
  let cur=new Map([[JSON.stringify(initial),1n]]),seq=[];
  for(let n=1;n<=nmax;n++){
    let val=n===1?1n:0n, newer=new Map();
    for(let [key,m] of cur)for(let nx of next(key)){if(nx===null)val+=m;else newer.set(nx,(newer.get(nx)||0n)+m)}
    seq.push(val);cur=newer;
  }
  return {seq,states,cache};
}

function brute(n,r,cyclic){
 let cnt=0,path=[1],used=new Set(path);
 function test(){for(let i=0;i<n;i++){
  let mask=0;
  for(let k=0;k<n;k++){
   mask|=1<<(path[(i+k)%n]-1);
   let c=0;
   for(let j=0;j<n;j++)if((mask>>j&1)&&(!cyclic&&j===n-1||!(mask>>(j+1)%n&1)))c++;
   if(c>r)return false;
  }
 }return true}
 function rec(){if(path.length===n){if(test())cnt++;return}
   for(let x=2;x<=n;x++)if(!used.has(x)){path.push(x);used.add(x);rec();used.delete(x);path.pop();}
 }
 rec();return cnt;
}

const table=[
  {
    "r": 1,
    "cyclic": false,
    "D": 2,
    "P": [
      0,
      1,
      1
    ],
    "Q": [
      1
    ]
  },
  {
    "r": 1,
    "cyclic": true,
    "D": 4,
    "P": [
      0,
      1,
      0,
      1
    ],
    "Q": [
      1,
      -1
    ]
  },
  {
    "r": 2,
    "cyclic": false,
    "D": 18,
    "P": [
      0,
      1,
      -1,
      1,
      3,
      2
    ],
    "Q": [
      1,
      -2,
      1
    ]
  },
  {
    "r": 2,
    "cyclic": true,
    "D": 45,
    "P": [
      0,
      1,
      -6,
      14,
      -14,
      11,
      -8,
      -12,
      8
    ],
    "Q": [
      1,
      -7,
      19,
      -25,
      16,
      -4
    ]
  },
  {
    "r": 3,
    "cyclic": false,
    "D": 582,
    "P": [
      0,
      1,
      -11,
      52,
      -136,
      217,
      -195,
      74,
      -78,
      66,
      260,
      -272,
      -32,
      32
    ],
    "Q": [
      1,
      -12,
      62,
      -180,
      321,
      -360,
      248,
      -96,
      16
    ]
  },
  {
    "r": 3,
    "cyclic": true,
    "D": 1132,
    "P": [
      0,
      1,
      -21,
      199,
      -1125,
      4229,
      -11139,
      21153,
      -29427,
      29662,
      -20530,
      12750,
      -21512,
      36852,
      -30848,
      8752,
      2816,
      -2240,
      384
    ],
    "Q": [
      1,
      -22,
      219,
      -1306,
      5205,
      -14638,
      29881,
      -44822,
      49398,
      -39500,
      22272,
      -8384,
      1888,
      -192
    ]
  }
];
for (const {r,cyclic,D,P,Q} of table){
  const d=D+1, m=d+Math.max(P.length-1,Q.length);
  const ans=enumerate(r,cyclic,Math.max(m,9));
  if(ans.states.size!==D||ans.cache.size!==D)throw Error("state count");
  const a=[0n,...ans.seq];
  for(let n=0;n<=m;n++){
    let v=0n;for(let j=0;j<Q.length&&j<=n;j++)v+=BigInt(Q[j])*a[n-j];
    if(v!==BigInt(P[n]||0))throw Error([r,cyclic,n]);
  }
  for(let n=1;n<=9;n++)
    if(a[n]!==BigInt(brute(n,r,cyclic)))throw Error(["brute",r,cyclic,n]);
}

console.log("All six rational forms and the independent small brute checks passed.");
