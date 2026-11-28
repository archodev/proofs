function prediction(k) {
  if(k===0)return [1n,1n,0n];
  const m=BigInt(Math.floor((k-1)/4)),r=(k-1)%4,t=4n**m;
  let [x,y]=[[0n,-(t+2n)/3n],[(1n-t)/3n,(t+2n)/3n],[-(2n*t+1n)/3n,0n],[-(2n*t+1n)/3n,-(2n*t+1n)/3n]][r];
  return [x*x+y*y,x,y];
}
function contained(k,x,y) {
  for(let j=0;j<k;j++){
    [x,y]=(x+y)%2n===0n?[(x+y)/2n,(y-x)/2n]:[(1n-x-y)/2n,(x-y-1n)/2n];
  }
  return x===0n&&y===0n;
}
let checkedInterior=0, minima=[];
for(let k=0;k<=22;k++){
  const [sn]=prediction(k), R=Math.floor(Math.sqrt(Number(sn))), s=Number(sn), ties=[];
  for(let x=-R;x<=R;x++)for(let y=-R;y<=R;y++){
    let v=x*x+y*y;
    if(v>s)continue;
    if(!contained(k,BigInt(x),BigInt(y))){
      if(v<s)throw Error("strictly closer exterior witness: "+[k,x,y]);
      ties.push([x,y]);
    }
    checkedInterior++;
  }
  if(ties.length===0)throw Error("nearest shell no missing point "+k);
  minima.push(ties);
}
for(let k=0;k<=512;k++){
  const [s,x,y]=prediction(k);
  if(contained(k,x,y))throw Error("listed witness is inside: "+k);
  if(k===64 && s!==1024819116160523378n)throw Error("published value mismatch");
}
text({checkedInterior,minima:minima.slice(0,13),verifiedExplicitWitnesses:kWitnessCount()});
function kWitnessCount(){return 513;}
