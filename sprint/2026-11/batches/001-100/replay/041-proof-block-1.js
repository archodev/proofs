function verify(){
 const gcd=(a,b)=>b===0n?a:gcd(b,a%b), lcm=(a,b)=>a/gcd(a,b)*b;
 let seed=88173;function next(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0;}
 const labels=[1n,2n,3n,4n,6n,12n]; let cases=0,trees=0;
 for(let trial=0;trial<200;trial++){
   const n=2+next()%4,A=Array.from({length:n},()=>[]),edges=[],m=Array.from({length:n},()=>labels[next()%labels.length]);
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(next()%4!==0){
     const a=labels[next()%labels.length];edges.push([i,j,a]);A[i].push([j,a]);A[j].push([i,a]);
   }
   let Q=1n;
   for(let i=0;i<n;i++){
     let qi=m[i];
     const L=Array(n).fill(1n);
     function paths(v,seen,d){
       if(v!==i)L[v]=lcm(L[v],d);
       for(const [j,a] of A[v])if(!(seen&(1<<j)))paths(j,seen|(1<<j),gcd(d,a));
     }
     paths(i,1<<i,0n);
     for(let j=0;j<n;j++)if(j!==i)qi=lcm(qi,j<i?L[j]:gcd(L[j],m[j]));
     Q*=qi;
   }
   const M=[...m,...edges.map(e=>e[2])].reduce(lcm,1n);
   const vals=Array(n).fill(0n);let count=0n;
   function rec(i){
     if(i===n){count++;return;}
     for(let v=0n;v<M;v+=m[i]){
       if(A[i].every(([j,a])=>j>=i||(v-vals[j])%a===0n)){vals[i]=v;rec(i+1);}
     }
   }
   rec(0);
   const power=M**BigInt(n);
   if(power%count!==0n||power/count!==Q)throw Error("index mismatch "+trial);
   const E=edges.concat(m.map((a,i)=>[i,n,a]));
   const D=Array.from({length:n+1},(_,i)=>i);let R=1n;
   function f(x){while(x!==D[x])x=D[x];return x;}
   function sp(k,left,prod){
     if(left===0){R=lcm(R,prod);trees++;return;}
     for(let i=k;i+left<=E.length;i++){
       const [u,v,a]=E[i],x=f(u),y=f(v);
       if(x===y)continue;D[x]=y;sp(i+1,left-1,prod*a);D[x]=x;
     }
   }
   sp(0,n,1n);
   if(Q!==R)throw Error("tree mismatch "+trial);
   cases++;
 }
 return {cases,trees};
}
console.log(verify());
