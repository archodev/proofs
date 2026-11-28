function build(W,H,closed){
  if(W<2||H<2)throw Error("use rectangle sides at least 2");
  const ids=new Map(), A=[];
  function vertex(key){if(!ids.has(key)){ids.set(key,A.length);A.push(new Set());}return ids.get(key);}
  function edge(u,v){if(u===v)throw Error("loop");A[u].add(v);A[v].add(u);}
  const sides=closed?[0,1]:[0], id=(s,x,y)=>vertex("V"+(x===0||x===W||y===0||y===H?"B":s)+":"+x+":"+y);
  for(const s of sides){
    for(let x=0;x<=W;x++)for(let y=0;y<=H;y++){
      const u=id(s,x,y);
      if(x<W)edge(u,id(s,x+1,y));
      if(y<H)edge(u,id(s,x,y+1));
    }
    for(let x=0;x<W;x++)for(let y=0;y<H;y++)if((x+y+s)%2===0){
      const bdy=[id(s,x,y),id(s,x+1,y),id(s,x+1,y+1),id(s,x,y+1)];
      let i=0;
      if(closed && (x===0||x===W-1) && (y===0||y===H-1))
        i=(x===W-1?1:0)+(y===H-1?(x===W-1?1:3):0);
      const [u,a,v,d]=Array.from({length:4},(_,j)=>bdy[(i+j)%4]);
      edge(u,v);
      for(const [k,t] of [[0,a],[1,d]]){
        const b=vertex("b"+s+":"+x+":"+y+":"+k), c=vertex("c"+s+":"+x+":"+y+":"+k);
        for(const z of [b,c]){edge(u,z);edge(v,z);}
        edge(t,b);edge(b,c);
      }
    }
  }
  return A;
}
function verify(W,H,closed){
 const A=build(W,H,closed), n=A.length, e=A.reduce((t,x)=>t+x.size,0)/2;
 let tested=0;
 for(let u=0;u<n;u++){
   const B=[...A[u]];
   for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++)
     for(let k=j+1;k<B.length;k++)for(let l=k+1;l<B.length;l++){
       const V=[B[i],B[j],B[k],B[l]], d=[0,0,0,0];
       tested++;
       for(let a=0;a<4;a++)for(let b=a+1;b<4;b++)if(A[V[a]].has(V[b])){d[a]++;d[b]++;}
       d.sort((a,b)=>a-b);
       if(d.join()==="1,1,2,2")return {W,H,closed,n,e,gem:[u,...V]};
     }
 }
 return {W,H,closed,n,e,tested,margin:17*e-48*(n-2)};
}
console.log(verify(2,3,true), verify(124,124,false));
