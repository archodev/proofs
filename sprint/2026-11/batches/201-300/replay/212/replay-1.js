const target=7;
let outer=0,dfsCases=0,nodes=0;
function solve(A,W,H){
  const widths=[];
  for(let w=1;w<W;w++)if(A%w===0&&A/w<H)widths.push(w);
  if(widths.length<target||widths.reduce((s,w)=>s+w,0)<2*W
     ||widths.reduce((s,w)=>s+A/w,0)<2*H)return;
  dfsCases++;
  const heights=widths.map(w=>A/w);
  const sky=new Int32Array(W),used=new Uint8Array(widths.length);
  function dfs(n){
    nodes++;
    let y=H,x=-1;
    for(let j=0;j<W;j++)if(sky[j]<y){y=sky[j];x=j;}
    if(x<0)return n===target;
    if(n>=target)return false;
    let run=0;while(x+run<W&&sky[x+run]===y)run++;
    for(let i=widths.length-1;i>=0;i--)if(!used[i]
       &&widths[i]<=run&&heights[i]+y<=H){
      const w=widths[i];sky.fill(y+heights[i],x,x+w);used[i]=1;
      if(dfs(n+1))return true;
      used[i]=0;sky.fill(y,x,x+w);
    }
    return false;
  }
  return dfs(0);
}
for(const A of [30,60,90,120,180,240,360,720])
  for(let W=1;W*W<=target*A;W++)if(target*A%W===0){
    const H=target*A/W;outer++;
    if([2,3,5].some(p=>A%p===0&&W%p===0&&H%p===0&&2*p>target))continue;
    if(solve(A,W,H))throw Error("candidate found");
  }
console.log({outer,dfsCases,nodes});
// {outer:140, dfsCases:64, nodes:26333}
