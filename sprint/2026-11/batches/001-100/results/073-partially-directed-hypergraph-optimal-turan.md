# The conjectured weighted Turán bound fails for partially directed hypergraphs

**Primary source:** [original statement](https://arxiv.org/html/2209.04894v2#S2).

**Scope:** Conj. 2.8: weighted T_k-free limiting density strictly exceeds 1 at the proposed weight for every k≥3.

[Primary source arXiv:2209.04894v2 §2, Conjecture 2.8](https://arxiv.org/html/2209.04894v2#S2) (also Dong dissertation C2.2.8, catalog Q273 / MathDB 351336) predicts π(T_k,θ_k)=1 for θ_k=(1−1/k)^(1−k). This is false for every k≥3. The k=2 proof in the source and the paper’s weaker counting theorem are unaffected.

## Counterexample with an improved exact restriction on the true threshold

Partition vertices into X,Y of asymptotic proportions a,1−a. Include all k-sets with exactly one X vertex as directed edges pointing to that sole X vertex. Include every k-set with at least three X vertices as an undirected edge. Leave k-sets with zero or exactly two X vertices absent.

Under Definition 1.10–1.11, the three edges of T_k have k−2 common core vertices and are obtained by appending the three pairs from three remaining vertices. Its one required directed edge points toward one endpoint outside that common core. The other two edge orientations can be ignored for containment. In a hypothetical copy, the required directed edge E therefore has an X head h and one Y tail u outside the core; its other k−2 vertices are all in Y. Let w be the third outside vertex. If w∈X, the required edge obtained from E by replacing u by w has exactly two X vertices, absent. If w∈Y, the required edge obtained from E by replacing h by w has zero X vertices, absent. This proof works for actual distinct finite vertices and does not depend on asymptotic count or on how orientations of the other two edges are forgotten.

At a=1/k, the directed density is β=(1−1/k)^(k−1). The undirected density is α=Pr[Bin(k,1/k)≥3]>0 for k≥3. Thus at the conjectured weight the weighted density is 1+α, strictly greater than 1. At k=3 this gives 28/27. This establishes the full negation of the universally quantified conjecture, and actually refutes every parameter k≥3.

Optimizing the threshold within this family gives an exact stronger upper bound. Let b=1−a. The missing density is M=b^k+binom(k,2) a²b^(k−2), and β=ka b^(k−1). Its weighted density exceeds 1 if θ>1+M/β. By AM–GM,
```
min_{a∈(0,1)} M/β
 = min_{a∈(0,1)} [b/(ka)+(k−1)a/(2b)]
 = sqrt(2(k−1)/k),
```
attained at a/b=sqrt(2/[k(k−1)]). Thus the critical weight asked for in the source Problem 2.7 is at most 1+sqrt(2−2/k). This is an upper bound on the true critical weight, not an exact solution to broader Problem 2.7.

## Independent all-directed witness

Even forbidding all undirected edges does not save the claimed density. Use the same outer split X,Y with all cross edges X¹Y^(k−1) directed to X, and recursively repeat the construction within X (leave Y empty). Cross-directed edges satisfy the preceding proof. If the directed edge E is entirely in X, and the extra outside vertex w in the T_k copy is in Y, both needed replacement supports would have k−1 vertices in X and one in Y. Since k−1≥2, that type is excluded. If w∈X, induction handles it. Thus every finite-depth construction is T_k-free. Two levels with fraction a=1/k already have limiting β=(1−1/k)^(k−1)(1+k^(−k)); weight gives 1+k^(−k)>1. Taking arbitrarily many levels yields β≥ka(1−a)^(k−1)/(1−a^k). For k=3 this is 3a(1−a)/(1+a+a²), maximized at a=(sqrt(3)−1)/2 with value 2sqrt(3)−3>4/9.

## Scope and prior screen

Containment uses the source convention that directions can be forgotten, but not newly assigned. The head of the required directed edge is one of the three noncore vertices, not a core vertex (it descends from T_2 carrying one directed edge). Latest exact title/author/conjecture and density-constant checks did not locate this correction; independent MathDB/Diderot/author-focused searches likewise did not locate it. Historical priority is not established by finite searches. The two witnesses refute the same conjecture, not two separate counts.
