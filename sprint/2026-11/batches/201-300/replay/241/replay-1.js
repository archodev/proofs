const X=3594641,L=X+100000; // plus max h ≈71,924
const sieve=new Uint8Array(L+1),pi=new Uint32Array(L+1);
sieve[0]=sieve[1]=1;
for(let p=2;p*p<=L;p++)if(!sieve[p])for(let j=p*p;j<=L;j+=p)sieve[j]=1;
let P=[];for(let p=1;p<=L;p++){pi[p]=pi[p-1]+1-sieve[p];if(p>2&&!sieve[p])P.push(p)}
let badM=[],tested=0,mMax=0,largestPrime=0;
for(let m=8;m<X;m++){
  if((m+1)*(m+1)<=79)continue;
  const h=42+Math.floor(m/50),y=m+h,pc=pi[y]-pi[m+1];
  if((pc-2)*m>2*h*h)continue;
  badM.push(m);mMax=m;
  for(let k=Math.max(79,m*m);k<(m+1)*(m+1);k++){
    let witness=0;
    for(let p of P){
      let b=k%p,a=((k-b)/p)%p;
      if(a+b>=p){witness=p;break;}
      if(p>k)break;
    }
    if(!witness){throw Error(JSON.stringify({FAIL:k,m,h,pc}));}
    largestPrime=Math.max(witness,largestPrime);tested++;
  }
}
console.log({X,L,fallbackBlocks:badM.length,fallbackK:tested,maxFallbackM:mMax,largestFirstWitness:largestPrime,largestFallbacks:badM.slice(-30)});
