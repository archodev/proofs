const primes=[];
for(let p=2;p<=79;p++) if(!primes.some(q=>p%q===0)) primes.push(p);
const integrals=[], fails=[];
for(let k=1;k<=78;k++){
  let C=1n, good=true;
  for(let j=1;j<k;j++){
    C=C*BigInt(k-j)/BigInt(j);
    if(j%2===0 && primes.some(p=>j%(p-1)===0 && (BigInt(k)*C)%BigInt(p)!==0n)) {
      good=false; break;
    }
  }
  if(good) integrals.push(k);
  if(!primes.some(p=>p>2 && k%p+((k-k%p)/p)%p>=p)) fails.push(k);
}
console.log({integrals,fails});
