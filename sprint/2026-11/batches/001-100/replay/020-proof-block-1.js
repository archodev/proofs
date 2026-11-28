function exact(t) {
const n=t**4, k=t**3, m=n-1, q=k-1,s=q;
let row=Array(k+1).fill(0n); row[0]=1n;
const diag=Array(s+1).fill(0n);
for(let i=1;i<=m;++i){
  const prev=BigInt(i-1);
  for(let j=Math.min(k,i);j>0;--j) row[j]=prev*row[j]+row[j-1];
  row[0]=0n;
  const a=m-i,b=q-a;
  if(a>=0&&a<=s&&b>=0) diag[a]=row[b];
}
let miss=0n,bin=1n;
for(let j=0;j<=s;++j){
   miss+=(j%2?-bin:bin)*diag[j];
   if(j<s) bin=bin*BigInt(s-j)/BigInt(j+1);
}
const star=diag[0], valid=star-miss;
return {n,k, fixedStarDominant:star>row[k], counterexampleLowerRatio7Decimals:Number((10000000n*valid)/star)/10000000, exactAtLeast9Tenths:10n*valid>=9n*star, exactAtLeastFourFifths:5n*valid>=4n*star};
}
const scales = process.argv.slice(2).map(Number);
console.log(...(scales.length ? scales : [4]).map(exact));
