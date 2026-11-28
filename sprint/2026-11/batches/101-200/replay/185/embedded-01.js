
function lr(a,b,g,T=1e18){
 let n=g.length,k=b.length;if(a.length>n||b.length>n||a.some((x,i)=>x>g[i])||b.some((x,i)=>x>g[i]))return 0;
 a=a.concat(Array(n-a.length).fill(0));
 let rem=b.slice(),used=Array(k).fill(0),prev=[],curr=[],ans=0;
 function line(i,j,old,c,p){
   if(ans>=T)return;
   if(i===n){if(!rem.some(Boolean))ans++;return}
   if(j===a[i]){line(i+1,g[i+1],c,[],k-1);return}
   let lo=old[j]===undefined?0:old[j]+1;
   for(let x=lo;x<=p;x++)if(rem[x]&&(x===0||used[x]<used[x-1])){
    c[j]=x;rem[x]--;used[x]++;line(i,j-1,old,c,x);used[x]--;rem[x]++;delete c[j];
   }
 }
 line(0,g[0],[],[],k-1);return ans;
}

const area=p=>p.reduce((a,b)=>a+b,0);

function data(M,L){
 const rep=(x,n)=>Array(n).fill(x);
 const lambda=rep(M,L);
 const mu=[M+1,M+1,...rep(M,L-2),3];
 const delta=[M+2,M+2,...rep(M,L-2),3,3];
 const theta=[...rep(2*M,L-2),M+3,M+3,M+2,M+2];
 let tableau;
 if(L===2)tableau=[rep(1,3),rep(2,3),[...rep(1,M-1),...rep(3,3)],[...rep(2,M-1),...rep(4,3)]];
 else tableau=[...Array.from({length:L-2},(_,i)=>rep(i+1,M)),
 rep(L-1,3),rep(L,3),[1,1,...rep(L-1,M-3),...rep(L+1,3)],[2,2,...rep(L,M-3),...rep(L+2,3)]];
 return {lambda,mu,delta,theta,tableau}
}
function verify(M,L,count=false){
 const {lambda,mu,delta,theta,tableau}=data(M,L),w=Array(L+3).fill(0),at=(r,c)=>tableau[r]?.[c-(lambda[r]||0)];
 for(let r=0;r<L+2;r++){
  const row=tableau[r],start=lambda[r]||0;
  if(row.length!==theta[r]-start)throw 'shape';
  for(let j=row.length-1;j>=0;j--){
   const v=row[j],up=at(r-1,start+j);if((j+1<row.length&&v>row[j+1])||(up!==undefined&&v<=up))throw 'SSYT';
   w[v]++;if(v>1&&w[v]>w[v-1])throw 'reverse ballot';
  }
 }
 if(delta.some((d,i)=>d!==w[i+1]))throw 'content';
 const sum=(a,i,j)=>area(a.slice(i-1,j));
 if(sum(mu,2,L)+sum(mu,3,L+1)-sum(theta,1,L-1)!==1)throw 'Horn certificate';
 if(count&&(lr(mu,mu,theta)!==0||lr(lambda,delta,theta)!==1))throw 'independent LR counts';
}

for(let M=3;M<=70;M++)for(let L=2;L<=35;L++)verify(M,L);
for(let M=3;M<=22;M++)for(let L=2;L<=8;L++)verify(M,L,true);
console.log({tableauAndInequality:68*34,independentLRCoefficients:20*7});
