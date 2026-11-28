# Four-variable FindStat equidistribution via marked contraction

**Source:** [Original problem](https://mathoverflow.net/questions/290487/equidistribution-of-the-number-of-occurrences-of-a-vincular-pattern-and-a-simpl).

**Full all-\(n\) proof of the original four-variable refinement, hence also the univariate question.** There is a simple explicit bijection for the univariate statistic, preserving the first-entry/maximum and record-minimum refinements too. A contraction/expansion bijection on marked successions proves the fourth variable, in fact retaining the full set of succession labels up to a permutation that depends only on the first entry.

Primary [FindStat, MathOverflow 290487 (Jan. 2018)](https://mathoverflow.net/questions/290487/equidistribution-of-the-number-of-occurrences-of-a-vincular-pattern-and-a-simpl), no posted answers, prior numerical check \(n\le8\). Crucial exact source convention: on the right, **only** the vincular-statistic and right-to-left maximum count are composed with \(K\circ S\); the exponents of \(x\) and \(y\) are \(s_{237}(\pi)\), \(s_{991}(\pi)\) on the original permutation. The counterexample that would arise from mistakenly composing \(s_{237}\) is not relevant to this literal question. Exact source/title/number and map/statistic searches did not locate earlier proof; [Elder et al. arXiv:2206.13409v3](https://arxiv.org/html/2206.13409v3) Prop. 4.35 proves a different Lehmer-code-rotation homomesy for \(s_{1084}\).

## Definitions and removal of the composite maps

For a permutation \(\pi\) of \([n]\), let \(d_j(\pi)\) denote the position of value \(j\) in its one-line word; let \(\operatorname{lmin},\operatorname{rmin},\operatorname{rmax}\) denote the numbers of left-to-right minima, right-to-left minima, and right-to-left maxima. For \(n\ge2\) write
\[
 a(\pi)=\pi(1),\quad
 Q_L(\pi)=\begin{cases}n-\pi(2),&\pi(1)<\pi(2),\\0,&\pi(1)>\pi(2),\end{cases}
\]
\[
 \mathcal S_L(\pi)=\{i: i\text{ is immediately followed by }i+1\text{ in }\pi\},\qquad
 \mathcal S_R(\rho)=\{i:\rho(i)=i+1\}.
\]
These are exactly \(s_{54}, |1|23,s_{441},s_{237}\), respectively (the last two taken as cardinalities).

[FindStat Mp00068](https://www.findstat.org/MapsDatabase/Mp00068/) uses \(\sigma=S(\pi)=\pi.\texttt{simion_schmidt}(\texttt{avoid=[1,2,3]})\). It keeps the left-to-right minima values at their original positions and fills all other positions with the unused values in decreasing order. The latter property also follows from 123-avoidance: if nonrecord values at \(j<k\) increase, some earlier value below \(\sigma(j)\) makes a forbidden 123. [FindStat Mp00089](https://www.findstat.org/MapsDatabase/Mp00089/) uses Sage \(\texttt{c*pi.inverse()}\), whose [official default](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/permutation.html) composes from left to right: \(c\) acts first. Thus
\[
 K(\sigma)=(d_2(\sigma),d_3(\sigma),\ldots,d_n(\sigma),d_1(\sigma)).
\]
Using the opposite multiplication convention would pose a different question.

Let \(b=d_1(\pi)=d_1(\sigma)\). The final entry \(b\) of \(K(\sigma)\) is always a right-to-left maximum, and its remaining right-to-left maxima are precisely the \(d_j(\sigma)>b\). Indeed the suffix of \(\sigma\) after its 1 consists only of nonrecords and decreases, so every value \(j\) there is to the right of every larger value. Therefore
\[
 \operatorname{rmax}(K(S(\pi)))=n+1-d_1(\pi)=:P_R(\pi).
\]
If \(2\) follows \(1\) in \(\pi\), it is not a left-to-right minimum, and is the smallest nonrecord value; after \(1\) there are no more record minima, so \(S(\pi)\) ends in \(2\). Then the first entry of \(K(\sigma)\) is \(n\), so \(|123|\) in the source's anchored sense is zero. If \(2\) precedes \(1\) in \(\pi\), it is a left-to-right minimum and \(d_2(\sigma)=d_2(\pi)\). All values \(\ge3\) lying after 2 in \(\sigma\) are nonrecords and decrease in \(\sigma\). Thus the entries of \(K(\sigma)\) exceeding \(d_2(\sigma)\) whose labels are \(\ge3\) decrease, and can form an increasing pair only with the final entry \(b\) as its second element. The eligible first element of this pair has \(\sigma\)-position strictly between \(d_2\) and \(d_1\), and every such position contributes. This proves
\[
 |123|\bigl(K(S(\pi))\bigr)=\max(0,d_1(\pi)-d_2(\pi)-1)=:Q_R(\pi),
\]
where \(|123|\) means a 123 occurrence anchored at the first position, namely the question's vertical-bar prefix notation, not an additional end anchor.

Hence exactly the original identity is now the joint equidistribution of
\[
 (Q_L(\pi),a(\pi),|\mathcal S_L(\pi)|,\operatorname{lmin}(\pi))
\quad\text{and}\quad
 (Q_R(\rho),P_R(\rho),|\mathcal S_R(\rho)|,\operatorname{rmin}(\rho)).
\]
The \(n=1\) case is immediate: both pattern/succession counts are zero and both other exponents are one.

## The marked bijection

Fix \(a=\pi(1)\). Define an involution on values by
\[
 \kappa_a(b)=b\quad(b\le a),\qquad \kappa_a(b)=n+a+1-b\quad(b>a).
\]
Define, for \(i\in[n-1]\), a permutation of potential marked labels
\[
 \mu_a(i)=n+1-\kappa_a(i+1)
 =\begin{cases}n-i&i<a,\\i+1-a&i\ge a.\end{cases}
\]
The branches partition \([n-1]\) into two disjoint output intervals, so this is bijective.

Given a left permutation \(\pi\) and any marked set \(M\subseteq\mathcal S_L(\pi)\), contract every maximal chain of marked consecutive-value ascents into its leading (smallest) value. Equivalently delete exactly the entries \(i+1\) for \(i\in M\). Apply \(\kappa_a\) to all remaining leaders, giving a word \(\tau=(\tau_1,\ldots,\tau_m)\) on its set of retained labels \(V\), with \(\tau_1=a\). Construct \(\rho\) by the following direct assignment:
1. For \(R=\mu_a(M)\), force \(\rho(r)=r+1\) at every row \(r\in R\), marking these superdiagonal entries.
2. The available column labels are \([n]\setminus (R+1)\); list them increasingly as \(c_1<\cdots<c_m\). Set
\[
 \rho(n+1-\tau_j)=c_j\qquad(1\le j\le m).
\]
The latter row indices are exactly \([n]\setminus R\), by the deletion and definition of \(\mu_a\). Thus this defines a permutation.

**Weight preservation.** Since \(c_1=1\), \(d_1(\rho)=n+1-a\), so \(P_R(\rho)=a\). If the first marked block had length greater than one, then \(\pi(2)=a+1\), \(a\in M\), and \(\mu_a(a)=1\) forces \(\rho(1)=2\). Consequently \(Q_R(\rho)=n-a-1=Q_L(\pi)\). If the first block is a singleton, then \(a\notin M\) and \(1\notin R\), so \(c_2=2\) and \(\tau_2=\kappa_a(\pi(2))\). Thus \(d_2(\rho)=n+1-\kappa_a(\pi(2))\). For \(\pi(2)<a\) the position of 2 is later than that of 1 and both statistics are zero; for \(\pi(2)>a\) their gap less one is \(n-\pi(2)\), as wanted.

Contraction preserves left-to-right minima, since any dropped value has a smaller retained leader earlier in its marked block. Complementing values \(>a\) preserves them too, since none of those values can be a left-to-right minimum and high values remain high. Standardize \(\tau\) by replacing each entry by its rank in \(V\), obtaining \(\eta\). In order of retained rows and columns the output permutation is \(\operatorname{rev}(\eta^{-1})\): the \(j\)th retained column has relative row index \(m+1-\eta(j)\). An inverse preserves the number of left-to-right minima (transpose the plot: a left-to-right minimum has no point strictly southwest); reversing position order then carries left-to-right minima to right-to-left minima. Inserting the forced superdiagonal entries preserves the right-to-left minima count. Each inserted entry \(r+1\) at row \(r\) has \(r\) smaller values but only \(r-1\) earlier positions, so it has a smaller value to its right and is not a right-to-left minimum. If an inserted entry is a smaller right-hand witness against an otherwise retained record, following decreasing witnesses to the right eventually finds an unmarked witness, since a terminal right-to-left minimum cannot be inserted. Thus \(\operatorname{rmin}(\rho)=\operatorname{lmin}(\pi)\). Finally \(|R|=|M|\).

**Inversion.** Given a right permutation \(\rho\) with any subset \(R\subseteq\mathcal S_R(\rho)\) marked, recover \(a=n+1-d_1(\rho)\) and \(M=\mu_a^{-1}(R)\), remove forced rows and their columns, and read the surviving row indices in increasing column order. Reflect those row indices \(r\mapsto n+1-r\) to recover \(\tau\), and apply \(\kappa_a\) again to get the original leaders. They are exactly the values other than \(i+1\) for \(i\in M\); expand each leader by its unique prescribed increasing chain in \(M\). The first leader is \(a\), since its surviving column label was 1. Row \(d_1(\rho)\) could not be marked, because it contains 1, so \(a-1\notin M\) if \(a>1\); equivalently \(a\) is indeed a leader. The expansion yields exactly the left marked object with the required selected bonds. This proves bijectivity.

Sum over all marked subsets with coefficient \(t^{|M|}\) and the other three weights unchanged. This replaces \(x^{\#\text{successions}}\) by \((1+t)^{\#\text{successions}}\) on both sides; set \(t=x-1\) to prove precisely the claimed four-variable polynomial identity.

## Unmarked consequences

With \(M=\varnothing\), the bijection is particularly short: complement only the values above the first entry \(a\), take the inverse word, then reverse positions. This is an explicit permutation bijection preserving the primary \(Q\) and the two \(p,y\) refinements under the exact simplification above. Consequently, for \(n\ge2\), the univariate count at \(Q=r>0\) is \((n-r-1)(n-2)!\) for \(r\le n-2\), by fixing \(\pi(2)=n-r\) and choosing its smaller first entry; all other positive values have count zero. The zero count is \((n+2)(n-1)!/2\).

The marked proof also retains the full succession set distribution, not just its size. In a fixed \(a,Q,y\) fiber, for every specified \(M\) it gives a bijection between left permutations whose succession set contains \(M\) and right permutations whose superdiagonal set contains \(\mu_a(M)\). Inclusion–exclusion on the subset lattice gives the same equality for the *exact* sets.

The exact set statement can also be turned into an explicit ordinary permutation bijection without lexicographic ranking, if desired. Fix \(a,Q,y\) and an exact set \(M\). On the left take signed objects \((\pi,U)\) for \(M\subseteq\mathcal S_L(\pi)\) and \(U\subseteq\mathcal S_L(\pi)\setminus M\), with sign \((-1)^{|U|}\). On the right use \(\mu_a(M)\) and analogous \(V\). Apply the marked bijection using \(M\cup U\) and distinguish \(\mu_a(M)\) from \(V=\mu_a(U)\); this is a sign-preserving bijection \(F\). Each side has a sign-reversing involution toggling the least actual event outside its mandatory set; it has a fixed point exactly for objects with the exact set. Pull the right involution through \(F\). The two involutions generate a finite graph of alternating paths and cycles on left signed objects. Start at a fixed point of the left involution; if not also fixed by the pulled-back one, follow the path starting with the pulled-back edge. Both path endpoints must be positive fixed objects (extra sets empty), so path length is even and the other endpoint is fixed by the pulled-back involution. Apply \(F\) there. This procedure pairs exactly the two sets of unmarked fixed objects and can be reversed, giving a fully weight-preserving permutation bijection by a finite toggle algorithm. The simpler empty-mark map suffices for the original requested univariate bijection.

Independent exact sanity check: both the explicit Simion–Schmidt/Kreweras simplification and all marked forward/inverse round-trips were checked for every permutation up to \(n=8\), with respective marked-object totals \(1,3,11,49,261,1631,11743,95901\). The argument is all-\(n\) and does not depend on bounded testing.
