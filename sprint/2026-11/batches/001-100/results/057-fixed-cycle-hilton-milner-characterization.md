# Exact extremal structure of noncentred fixed-cycle permutation families

**Primary source:** [original statement](https://arxiv.org/html/2608.20248#S7).

**Scope:** Conj. 7.2: eventual structure for every fixed α<1: largest noncentred intersecting families are a star restricted to hit one outsider, plus that outsider.

**Status: complete proof of the printed structural conjecture, for each fixed 0<α<1 and all sufficiently large n uniformly over positive integers k≤n^α.** This is not the neighboring quantitative Conjecture 7.1 and does not rely on it. Source: [Raghu Tej Pantangi, Intersecting families of permutations with a fixed number of cycles, Conjecture 7.2](https://arxiv.org/html/2608.20248#S7). Work with directed arcs (i,σ(i)); intersections mean sharing an arc, and non-centred means no arc belongs to the whole family. Write A=Sym(n,k), with fixed points counted as cycles, and c(m,j)=|Sym(m,j)|. For an arc set S, A[S] denotes its completions in A; A(S) denotes the family of these completions after removing S. Let M=max{c(n−1,k),c(n−1,k−1)}, the largest star size. Every arc is allowed as a center if its star is nonempty.

The proof uses the random-halving consequence of the spread lemma, stated at [Kupavskii, Erdős–Ko–Rado type results for partitions via spread approximations, Theorem 10 and proof of Theorem 13](https://arxiv.org/html/2309.00097). The rest of the requisite spread estimates and approximation are given below. No exact public settlement was located from searches of the target and related titles by this checkpoint; that is not a priority claim.

## 1. Conditional avoidance and spread

Fix a constant α<1. All estimates are uniform for 1≤k≤n^α. Let m∈{n,n−1,n−2}, 1≤j≤k, and let F be a forbidden partial permutation on m labels with f≤k+2 loops. A partial permutation has distinct source rows and distinct target columns. For n sufficiently large, the following statements hold with absolute constants a>0 and C>0:

    (i) |Sym(m,j) avoiding F| ≥ a exp(−C kf/n)c(m,j);
    (ii) Sym(m,j) avoiding F is r-spread with r=n/(C k).

A nonempty family is r-spread if the probability of containing any given arc set X under its uniform law is at most r^(−|X|). We may take C larger wherever needed, so the same r works for all applications.

**Avoiding nonloops by conjugation switching.** On M₀ labels, fix any fixed-point-free cycle type and a forbidden partial permutation containing no loops. Expose its forbidden arcs in any order. For a current forbidden arc (u,v), let U be the permutations of the chosen type that avoid the earlier forbidden arcs but map u to v, and V those that also avoid (u,v). For σ∈U conjugate by transposition (v z). Exclude z=u,v,σ(v). Since σ has no fixed points, and the only predecessor of v is u, the resulting arcs changed are

    u→z,   σ⁻¹(z)→v,   v→σ(z),   z→σ(v).

The first cannot be earlier-forbidden since their source rows exclude u; the second cannot be earlier-forbidden since their target columns exclude v. For the third at most one z is forbidden (σ injective); for the fourth likewise (earlier forbidden targets distinct). Thus at least M₀−5 choices of z produce members of V. The map (σ,z)→σ' is injective because z=σ'(u) and conjugating back recovers σ. Hence |V|≥(M₀−5)|U|, so the conditional avoidance probability at each step is at least 1−1/(M₀−4). There are at most M₀ steps. For M₀≥10, this gives a uniform positive lower bound a=e^(−3), using log(1−x)≥−x/(1−x).

In a uniform permutation of any fixed cycle type with j≤k cycles, the set of its t fixed points is a uniform t-subset of the m labels. Avoiding f forbidden loops has probability

    ∏_(i=0)^(t−1) (1−f/(m−i)) ≥ exp(−C kf/n),

since f,t≤k+2=o(n). After those fixed labels are selected, apply the nonloop switching on the other M₀=m−t labels with the induced subset of forbidden nonloops; arcs incident with fixed labels are already avoided. This proves (i) after mixing over the cycle types.

For (ii), first condition only on avoiding the forbidden loops. Given the cycle type, the fixed positions are still a uniform t-subset of the m−f allowed labels. The probability of including any x₀ specified fixed positions is at most (k/(m−f))^x₀. Given the fixed positions, x₁ specified nonloops either are impossible, or form directed paths and directed cycles on the M₀ unfixed labels. To bound their probability, uniformly label a fixed model of the unfixed cycle type. Let p be the number of nontrivial path components and d the number of prescribed directed cycle components, of lengths ℓ₁,…,ℓ_d. The constraints use v=x₁+p model vertices. There are at most M₀^p choices for their path starting vertices and at most ∏_(i=1)^d (kℓ_i) choices for their cycle starting vertices, because the model has at most k cycles. After starting vertices are specified, all other model vertices of the constraints are prescribed. Thus the probability is at most

    M₀^p k^d ∏ℓ_i / (M₀)_(fall v)
       ≤ (2e²k/M₀)^x₁.

Here (M₀)_(fall v)≥(M₀/e)^v, v≤2x₁, d≤x₁, and ∏ℓ_i≤2^x₁. The falling factorial bound follows because the geometric mean of its largest v factors is at least that of all M₀ factors and M₀!≥(M₀/e)^M₀. Since both M₀ and m−f are at least n/2 for large n, the mixed probability for the x₀+x₁ specified arcs, conditional on no forbidden loops, is at most (C₁k/n)^(x₀+x₁). Finally, conditioning further on avoidance of the nonloops increases any probability by at most a^(−1), uniformly by the switching. Absorb that factor into the constant per arc for a nonempty query. This proves (ii).

**Contraction.** For a fixed feasible S of one or two arcs, the standard path contraction (also [Pantangi, Lemma 3.2](https://arxiv.org/html/2608.20248#S3)) leaves m=n−|S| labels, requires j=k−ν(S) cycles, and bijects each nonprescribed compatible original arc with an induced arc between path components, including loops. Here ν(S) counts the cycles already closed inside S; completed components are removed, paths become single labels, and an unspecified compatible arc runs from the last vertex of one current path to the first of another. If a forbidden partial permutation F₀ avoids S as a set of arcs, delete its incompatible arcs, and the rest maps injectively to a forbidden partial permutation F. At most |S|≤2 new forbidden loops can be created, since only nonsingleton path components can create an induced loop from an original nonloop. The loop count f is also at most |F₀|. Thus (i) and (ii) apply whenever F₀ lies in an outsider of A and 1≤j≤k; each outsider has at most k fixed points. The spread bound is transported by the bijection of available arc labels. In particular the ambient A and all nonempty one-arc star residuals are r-spread (take F₀ empty).

A coarse but convenient bound for every feasible |S|=2 case used below is

    c(n−2,k−ν(S)) ≥ n^(−5) M.                    (1)

For m=n−2 the ratio between two adjacent positive cycle-count levels on m labels is between 1/binom(m,2) and binom(m,2). Indeed a transposition either merges two cycles or splits one, and each permutation in those two adjacent levels has at least one neighbor in the other (provided both levels exist), with degree at most binom(m,2). Use double counting. Now c(n−1,l)=(n−2)c(n−2,l)+c(n−2,l−1) for l=k,k−1. Each nonzero c(n−2,l') appearing here has |l'−(k−ν(S))|≤2. Hence M≤n·binom(n−2,2)² c(n−2,k−ν(S)), giving (1); zero terms are harmless.

## 2. A large non-centred competitor, and a centre for any maximum family

There is a non-centred Hilton–Milner family with at least M/3 members for n sufficiently large. Choose a largest star A[e₀], put e₀=(r,s), and choose an outsider π having k−1 fixed points and one long cycle, with r and (if distinct) s in that cycle, ordered so π(r)≠s. Take the n−k−O(1) long-cycle arcs compatible with e₀, additionally removing one edge of the path from s to r when r≠s. Then any one or two chosen arcs together with e₀ close no cycles beyond the loop at e₀ if r=s. Indeed the original compatible arc set is acyclic on that long cycle after the incompatible arcs are removed, and the only extra possible cycle would close through the forbidden path. If e₀ is a loop it is an independent already-closed component.

For completeness, uniformly for m=n−O(1) and 1≤l≤k, c(m−1,l)/c(m,l)=(1+o(1))/n. Use the defining product c(m,l)=(m−1)! e_(l−1)(1,1/2,…,1/(m−1)). For l≥2, the elementary symmetric near-ratio e_(l−2)/e_(l−1) on these variables is at most (l−1)/(H_(m−1)−H_(l−2)), from summing a missing variable over each (l−2)-subset. The harmonic difference is at least 1 for large n, so c(m−1,l−1)/c(m−1,l)=O(l) (and is zero for l=1). The recurrence for c then proves the ratio claim. By contraction, individual candidate-edge probabilities within the star are (1+o(1))/n and pair probabilities (1+o(1))/n². The first two Bonferroni terms therefore show that at least (1/2−o(1))M star members intersect π. Adding π yields the desired competitor. It is non-centred: π misses e₀, and any distinct arc f meets this star in at most M/r members by Section 1. No arc can therefore be common to its star portion and π.

Let G be an extremal non-centred intersecting family; |G|≥M/3. We now find a star A[e₀] with

    B=G∖A[e₀],  b=|B|≤nM·2^(−q−1),  q=⌊sqrt(r)/10⌋.      (2)

Here and below r=n/(Ck), and r/log^D n→∞ for every fixed D. A standard consequence of the cited spread lemma is that two families whose sets have size at most n and which are both R-spread for R>2^12 log₂(2n) have disjoint members: a uniform random half of the ground set contains a member of either family with probability >1/2, so apply this to complementary halves. It remains true after retaining at least half of a family, with its spread parameter divided by 2 (for nonempty queries use 2R^(−|X|)≤(R/2)^(−|X|)).

Here is an explicit spread approximation giving (2). From any current remainder Q⊆G, choose an inclusion-maximal T with |Q[T]|≥|Q|(r/2)^(−|T|). Such T exists, and Q(T) is (r/2)-spread by maximality. If |T|>q, the ambient bound |Q[T]|≤|A|r^(−|T|) gives |Q|≤|A|2^(−q−1); stop and make Q the remainder. Otherwise record T and remove Q[T], iterating until empty or stopped. The family of recorded cores is intersecting, including pairwise comparison of a core with itself. If two were disjoint, remove from each of their spread residuals the sets meeting the other core. By spread, at most 2q/r<1/2 are removed. The random-halving lemma then finds disjoint residual sets, and adjoining the disjoint cores gives disjoint elements of G, contradiction. In particular no recorded core is empty.

If the recorded cores are non-centred, pick one T₀ and for each x∈T₀ a recorded T_x not containing x. Every recorded core meets T₀ at some x and meets T_x at some y≠x. Thus every nonremainder element of G lies in a union of at most q² stars with two prescribed arcs, each of size at most M/r by Section 1. The union has size at most M/100 and the remainder is at most |A|2^(−q−1)≤nM2^(−q−1)=o(M). Here |A|≤nM follows by partitioning A according to the image of any chosen label. If there are no recorded cores then G is entirely in the remainder and the same contradiction arises. Therefore the recorded cores have a common arc e₀ with nonempty star, proving (2). Since G is non-centred, b≥1.

## 3. Two outsiders always give a usable distinguishing arc

For an outsider π not containing e₀, let P(π) be its n−2 arcs compatible with e₀, obtained by dropping the arc in the row r and the arc in column s. This set uniquely determines π among outsiders: only two rows and two columns remain, and exactly one of the two bijections uses the centring arc. For any two distinct outsiders π,τ we can order them so there is an arc e∈P(π)∖P(τ) such that {e₀,e} is feasible with 1≤k−ν({e₀,e}). Such an arc is then not in τ at all.

If k≥3 every e∈P(π) is feasible, since two arcs close at most two cycles and k=o(n). If k=1 the star is nonloop, outsiders have no loops, and the only unusable arc is the reverse of e₀. Removing that one arc from both distinct equal-size sets P(π),P(τ) cannot make them equal. For k=2 and e₀ a nonloop there is no difficulty, since at most one cycle can close. For k=2 and e₀ a loop at r, ignore outsider loops (the only unusable arcs). If one outsider has a loop and the other does not, the two surviving arc sets have different sizes, since each outsider has at most one loop and no loop at r. If neither has one, the original distinct P sets remain. If both have one, the same surviving arc set would describe the same directed path on n−2 vertices, obtained by removing r from the single long cycle. Its isolated missing label other than r is precisely the single loop (n≥4); hence the two original P sets would agree, impossible. This gives the claim in every case.

## 4. The outsider number equals one

Write G₀=G∩A[e₀]. For every outsider π∈B, let Hπ denote the set of members of A[e₀] intersecting π, without including π itself. We have G₀⊆Hπ, so |Hπ|≥|G|−b≥M/4. It follows that Hπ∪{π} is a valid non-centred family for every such π: π misses e₀, and any other arc is in at most M/r members of A[e₀]. We show that b≥2 contradicts maximality by exhibiting more than b missing members of one Hπ.

**Small b.** For two distinct outsiders use the ordering and usable e from Section 3. Every completion of {e₀,e} avoiding τ belongs to Hπ\G₀. By contraction, (1), and Section 1(i), there are at least

    Δ = a M n^(−5) exp(−C k(k+2)/n)

such completions (at most k+2 forbidden loops after contraction). Thus if b≤Δ/2 then |G|≤|Hπ|−Δ+b<|Hπ|+1, contradiction.

**Larger b.** Assume b>Δ/2 and let D=log(M/b). By (2), D≥(q+1)log 2−log n and therefore D/log n→∞. By b>Δ/2, D=O(k²/n+log n)=o(n). Extract an inclusion-maximal T with |B[T]|≥b(r/2)^(−|T|). Its residual B(T) is r/2-spread. Comparing to the ambient r-spread bound gives

    |T|≤log(|A|/b)/log 2≤(D+log n)/log 2=O(D)=o(n).

Fix π in B. Choose a compatible nonloop arc e∈P(π)\T that is not the opposite of e₀. Such an arc exists because |P(π)|=n−2, π has at most k loops, |T|=o(n), and there is at most one opposite arc. Then S={e₀,e} is feasible with j=k−ν(S)≥1 (ν(S) is just the loop count of e₀, and its star is nonempty). Also S is disjoint from T since no outsider contains e₀.

Let C be all members of A[S] avoiding every arc of T. Contract S. The induced forbidden matching has at most |T| loops, and at most k+2 loops because T lies in an outsider and contraction creates at most two. By Section 1 and (1),

    |C| ≥ a M n^(−5) exp(−C k|T|/n) > 2b            (3)

for large n. To verify the strict inequality, subtract log b: the logarithm of the lower-bound ratio is at least D−5 log n+log a−C k|T|/n=(1−o(1))D, since |T|=O(D), k/n=o(1), and D/log n→∞.

Every C member belongs to Hπ. If at least half of C belonged to G₀, the family obtained by stripping S from C∩G₀ would be r/2-spread by Section 1(ii), since the whole family C(S) is r-spread. Retain in B(T) only the sets not containing e. At least a 1−2/r≥1/2 fraction remains, so this family is r/4-spread. It also avoids e₀ automatically. Apply random halving to find a disjoint pair of these two residuals. Adding S to the first and T to the second preserves disjointness: C avoided T, the selected outsider avoids S, and T∩S=∅. This contradicts intersectingness of G. Thus more than half of C is absent from G₀. By (3) this is more than b missing Hπ members, leaving |G|<|Hπ|+1, contradiction again.

Therefore b=1. Write B={π}. Every element of G₀ intersects π. Any additional member of Hπ could be adjoined without harming intersection or non-centredness (adding sets cannot produce a common arc). Maximality of the size of G therefore forces

    G = Hπ ∪ {π}
      = {σ∈Sym(n,k): σ(r)=s and σ shares an arc with π} ∪ {π},

which is the claimed conclusion for every fixed α<1.
