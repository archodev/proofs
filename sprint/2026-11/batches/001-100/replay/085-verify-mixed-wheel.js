function scMixedWheelReplay(){
 const E=[[0,1],[0,2],[2,1],[0,3],[3,1],[0,4],[2,4],[3,4]],d=[2,2,2,2,3],n=5;
 const N=d.reduce((a,b)=>a*b,1),F=(1n<<BigInt(N))-1n,G=E.map(([u,v])=>Array.from({length:d[u]*d[v]},()=>0n));
 for(let a=0;a<N;a++){let t=a,X=[];for(let h of d){X.push(t%h);t=Math.floor(t/h);}E.forEach(([u,v],i)=>G[i][X[u]*d[v]+X[v]]|=1n<<BigInt(a));}
 let Z=[],total=0,unsat=0,realizable=0,first=null;
 function adapted(){
  let P=Array.from({length:3*n},(_,i)=>i);
  function rep(i){while(P[i]!==i)i=P[i];return i;}
  for(let j=0;j<E.length;j++)if(Z[j]>=0){let [u,v]=E[j],a=Math.floor(Z[j]/d[v]),b=Z[j]%d[v];P[rep(3*u+a)]=rep(3*v+b);}
  return d.every((h,v)=>new Set(Array.from({length:h},(_,a)=>rep(3*v+a))).size===h);
 }
 function go(i,cover){if(i===E.length){total++;if(cover===F){unsat++;if(!first)first=[...Z];if(adapted())realizable++;}return;}Z[i]=-1;go(i+1,cover);for(let j=0;j<G[i].length;j++){Z[i]=j;go(i+1,cover|G[i][j]);}}
 go(0,0n);
 const explicit=[[0,0],[1,0],[1,0],[0,1],[0,1],[1,0],[1,1],[1,2]];let b=0n;
 explicit.forEach(([a,c],i)=>b|=G[i][a*d[E[i][1]]+c]);
 if(b!==F)throw Error("explicit certificate fails");
 return {N,total,unsat,realizable,first,explicit};
}
console.log(scMixedWheelReplay());
