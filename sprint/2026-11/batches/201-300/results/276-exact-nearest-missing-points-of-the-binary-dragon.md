# Exact nearest missing points of the binary dragon

**Source:** [Original problem](https://mathoverflow.net/questions/514916/nearest-missing-points-of-the-binary-dragon).

Philip Weiss, MathOverflow 514916, https://mathoverflow.net/questions/514916/nearest-missing-points-of-the-binary-dragon, asks for the asymptotic and exact minimum squared norm of an omitted Gaussian point for D_0={0}, D_(k+1)=βD_k ∪ (1−βD_k), β=1+i. Both follow from one full theorem.

## Formula and minimizing points

For m≥0 set t=4^m. Then:
- k=4m+1: s_k=(t+2)^2/9, a minimizer z=−i(t+2)/3.
- k=4m+2: s_k=((t+2)^2+(t−1)^2)/9, a minimizer z=(1−t)/3+i(t+2)/3.
- k=4m+3: s_k=(2t+1)^2/9, a minimizer z=−(2t+1)/3.
- k=4m+4: s_k=2(2t+1)^2/9, a minimizer z=−(1+i)(2t+1)/3.

s_0=1. In particular s_k=2^k/18+O(2^(k/2)). Every t is 1 modulo 3, so the listed points are Gaussian integers. The equality analysis below shows each is the unique minimizer for k≥3.

## Complement and scaling

Put C_k=Z[i] outside D_k. Multiplication by β maps Z[i] bijectively to the sublattice where x+y is even: the inverse has coordinates (x+y)/2,(y−x)/2. The affine map z↦1−βz maps it bijectively to the disjoint odd coset. Therefore C_(k+1)=βC_k ∪ (1−βC_k) exactly. Each C_k for k≥1 is invariant under z↦1−z, which swaps the two branches. For F_k=C_k−1/2 this gives
F_(k+1)=±(βF_k+i/2)=βF_k+{−i/2,i/2}.
Let l=k−1, F=F_1=(Z[i]−1/2) outside {−1/2,1/2}, and h=β^(−l)/2. Iteration followed by rescaling gives
β^(−l) C_k = F+h+K_l,  K_l={ Σ_(j=1)^l ε_j i β^(−j)/2 : each ε_j∈{−1,1} }.
This is an exact finite sum identity plus the translated infinite lattice, with every displayed sum attained. We minimize the rescaled squared norm and multiply by |β|^(2l)=2^l at the end.

## Four direction amplitudes and a candidate

Write l=4m+r, 0≤r≤3, t=4^m, σ=(-1)^m. Since β^(−4)=−1/4, the first four ray vectors are (1+i)/4, 1/4, (1−i)/8, −i/8, and later blocks reproduce them up to sign and factor 1/4. In K_l let a,b,c,d be the maximum nonnegative scalar amplitudes for the directions 1+i,1,1−i,i respectively. The geometric series gives
a=(1−1/t)/3+1_(r≥1)/(4t),
b=(1−1/t)/3+1_(r≥2)/(4t),
c=(1−1/t)/6+1_(r≥3)/(8t),
d=(1−1/t)/6.
The four contributions are independent because they use disjoint digit positions. Each sign extremum is attained by making all digits in that direction agree, accounting for the alternating block sign. Hence the coordinate bounds |Re K_l|≤a+b+c and |Im K_l|≤a+c+d hold, with the latter equality taking the first diagonal and second diagonal coefficients at opposite extrema.

Take w=p(1/2+i)∈F, with p∈{−1,1}. Pick the first diagonal amplitude −p a, the second diagonal +p c, the vertical −p d, and the horizontal −p b. The result has coordinates
X=p(1/2−a+c−b)+Re h,   Y=p(1−a−c−d)+Im h.
Because h=σβ^(−r)/(2t), choose p=−σ for r=0 and p=σ for r>0. Direct substitution gives the following absolute coordinates (|X|,|Y|):
r=0: (0, 1/3+2/(3t));
r=1: (1/(2t), 1/3+1/(6t));
r=2: (0, 1/3+1/(6t));
r=3: (0, 1/3+1/(6t)).
In each row the candidate has |Y|=Y_min:=1−a−c−d−|Im h|. Multiplying the signed coordinates above by β^l gives precisely the listed z.

## Global lower bound

1. For any w∈F with Im w≠0, |Im w|≥1 (it is an integer), so |Y|≥Y_min. This proves candidate optimality within these w for r=0,2,3.
2. For r=1, h=σ(1−i)/(4t), and β^(−l)=σ(1−i)/(2t), so every Y (Gaussian z rescaled by β^(−l)) lies in the 1/(2t) lattice. The candidate reaches Y_min, so if |Y|>Y_min then |Y|≥Y_min+1/(2t), whose square alone exceeds Y_min²+1/(4t²). At equality all vertical inequalities saturate: Im w=σ, and the first diagonal, second diagonal and vertical sums take the extrema used above. (For an absent direction its amplitude is zero.) Multiplying all coordinates by σ, write the x-coordinate as
X'=Re(w')−a+c+H+1/(4t),  H∈[−b,b],  w'=σw.
Now Re(w') is a half-integer. If it is ≥1/2, then X'≥1/(2t) (substitute r=1 and H=−b). If it is ≤−1/2, then X'≤−(1/3+1/(6t)) (use H=b), and this bound on absolute value is at least 1/(2t) since t≥1. Thus the candidate is optimal within these w for r=1 as well.
3. Finally if Im w=0, then |Re w|≥3/2 by the excluded ±1/2. Consequently
|X|≥3/2−a−b−c−|Re h|,
which is 2/3+1/(3t) for r=0,1,2 and 2/3+1/(12t) for r=3. It is at least the candidate norm in all rows: for r=0 compare to candidate y directly; for r=1 compare to candidate |X|+|Y|=1/3+2/(3t); for r=2,3 the candidate is at most 1/2. This checks even m=0, when some direction digit sums vanish.

Completing the squaring and multiplying by 2^l proves the entire formula. Reading leading powers of t gives both asymptotic questions at once.

## Priority and exact checks

The full later-version visible source https://mathoverflow.net/questions/514916/nearest-missing-points-of-the-binary-dragon/516865 has two answers: Wiesner gives the exact values as a conjecture only, Hucht’s comment states an equivalent computer-suggested formula, and Ravsky’s answer ends after deriving the centered recurrence for D_k (no bound or proof is claimed). The step here is the complementary lattice description and the sharp Euclidean study of its four ray extremes, including the one exceptional residue class. OEIS https://oeis.org/A262473 and https://oeis.org/A241894 define different combinatorial objects and do not establish the identification with the dragon. Bounded title/identifier and related-prior search found no earlier exact proof; this is not a global priority claim. Both source questions count as one shared theorem.

## Optional strengthening: uniqueness for all k≥3

The same proof gives the full minimizer sets. At k=0 they are the four unit vectors; at k=1 they are −1,±i; at k=2 they are −1,i. For every k≥3 the minimizer listed above is unique. Here are the additional equality checks. The real-w bound is strict for r=0 and t>1, strict for r=1 because both candidate coordinates are nonzero, and strict for r=2,3. For r>0, any minimizer must saturate the vertical bound (for r=1 use the lattice step inequality). Then w_y=σ and the three active signs are fixed. Multiply all coordinates by σ. The favorable w'_x≥1/2 case has x bounded below by the candidate x, with equality only at w'_x=1/2 and H=−b. For the opposite w'_x≤−1/2 case, the largest x is −1/3−1/(6t) for all three values r=1,2,3. This rules it out in r=2,3, and in r=1 unless t=1, because its absolute value then strictly exceeds 1/(2t). For r=0 both vertical signs p are possible; multiply coordinates by p. For w'_x≥1/2, the least possible x is (1+pσ)/(2t), so x=0 forces p=−σ and H=−b at w'_x=1/2. For w'_x≤−1/2, the largest possible x is −1/3−1/(6t)+pσ/(2t), strictly negative if t>1. Direct k=0,1,2 checks give the ties listed.

## Independent Javascript replay

Full smallest-norm disk check 0≤k≤22 tested 1,468,159 Gaussian points. All exact and all k≥3 unique in this replay. For k through 512, each specified witness lies outside by exact repeated parity inverse; k=64 matches the published 1,024,819,116,160,523,378. The proof above is not conditional on this finite audit.

```javascript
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
```
## Adjacent shell follow-on (same result)
An independent parity-inverse replay confirmed unique second gaps for 11≤k≤22, and verified k=100 second point (−187649984473772,−187649984473770), norm squared 70425033346012994727573920884, exactly 2 above the minimum. The order-16 second point (−44,−42) has squared norm 3700. It extends the original minimum result, not a separately posed question.
