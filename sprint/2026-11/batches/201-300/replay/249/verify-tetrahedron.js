// Exact lower-bound check: four triangular face shapes determine a tetrahedron.
// A common integer symbol denotes one edge length. At most six are needed.
const edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const faces=[[0,1,3],[0,2,4],[1,2,5],[3,4,5]];
const idx=(i,j)=>edges.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));
const perms=[];
function gen(a=[]) {if(a.length===4){perms.push(a);return;}
  for(let i=0;i<4;i++)if(!a.includes(i))gen(a.concat(i));}
gen();
const maps=perms.map(p=>edges.map(([a,b])=>idx(p[a],p[b])));
const table=new Map(); let tested=0;
for(let w=0;w<6**6;w++) {
  const e=[]; let t=w;
  for(let i=0;i<6;i++){e.push(t%6);t=Math.floor(t/6);}
  const f=faces.map(v=>v.map(i=>e[i]).sort((a,b)=>a-b).join("")).sort().join("/");
  let can=Infinity;
  for(const p of maps){let s=0;for(const i of p)s=6*s+e[i];can=Math.min(can,s);}
  if(table.has(f) && table.get(f)!==can)throw Error("Nonunique tetrahedron: "+f);
  table.set(f,can);tested++;
}
console.log(JSON.stringify({tested,distinctFaceMultisets:table.size}));
