// Node.js or any standard JavaScript runtime.
// Exact verifier for the 12-point reflexibility counterexample.
const P = [[11,0],[16,1],[14,12],[0,7],[15,1],[15,6],
           [9,9],[9,2],[12,9],[11,3],[13,6],[7,7]];
const n=P.length, all=(1<<n)-1, path=[0], hist=Array(n).fill(0);
let total=0, branches=0, firstFour=null;
const orient=(a,b,c)=>(P[b][0]-P[a][0])*(P[c][1]-P[a][1])-
                      (P[b][1]-P[a][1])*(P[c][0]-P[a][0]);
const cross=(a,b,c,d)=>orient(a,b,c)*orient(a,b,d)<0
                     && orient(c,d,a)*orient(c,d,b)<0;
for(let a=0;a<n;a++) for(let b=a+1;b<n;b++) for(let c=b+1;c<n;c++)
  if(!orient(a,b,c)) throw Error("degenerate triple");
function dfs(mask) {
  ++branches;
  const k=path.length, last=path[k-1];
  if(mask===all) {
    // Vertex 0 fixes cyclic rotation; last > first fixes reversal.
    if(last<path[1]) return;
    for(let i=1;i+1<k-1;i++) if(cross(last,0,path[i],path[i+1])) return;
    let area2=0;
    for(let j=0;j<n;j++) {
      const [ax,ay]=P[path[j]], [bx,by]=P[path[(j+1)%n]];
      area2+=ax*by-bx*ay;
    }
    if(area2===0) throw Error("zero area simple polygon");
    let reflex=0;
    for(let j=0;j<n;j++) 
      reflex+=Number(orient(path[(j+n-1)%n],path[j],path[(j+1)%n])*area2<0);
    ++hist[reflex]; ++total;
    if(reflex===4 && !firstFour) firstFour=path.slice();
    return;
  }
  choices: for(let a=1;a<n;a++) if(!(mask&(1<<a))) {
    // Every previous edge other than the final edge is disjoint in endpoints.
    for(let j=0;j+1<k-1;j++) if(cross(last,a,path[j],path[j+1])) continue choices;
    path.push(a); dfs(mask|(1<<a)); path.pop();
  }
}
dfs(1);
if(total!==12232 || hist[4]!==4770 || hist[5]!==6663 || hist[6]!==799 || hist.slice(0,4).some(Boolean))
  throw Error("reflex-count certificate mismatch: "+JSON.stringify(hist));
console.log(JSON.stringify({total,branches,hist,firstFour}));
