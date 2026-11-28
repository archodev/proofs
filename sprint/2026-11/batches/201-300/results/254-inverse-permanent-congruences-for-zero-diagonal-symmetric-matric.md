# Inverse-permanent congruences for zero-diagonal symmetric matrices

**Source:** [Original problem](https://mathoverflow.net/questions/513259/conjectured-congruences-for-the-permanent-of-inverse-of-matrix).

Source: https://mathoverflow.net/questions/513259/conjectured-congruences-for-the-permanent-of-inverse-of-matrix (July 2026 source, as displayed). It asks (1) per(M^-1)=1 mod8 for a simple graph adjacency matrix M invertible mod8 and (2) 2per(M)+per(M^-1)-3=0 mod24 for M invertible mod24. **Both hold for every integer symmetric zero-diagonal M; its off-diagonal entries need not be 0/1.** The suggestion to allow arbitrary *even* diagonals is false for both. Related original public MO 513095/Teitler proves only the signed per/det mod4 congruence. Knezevic–Cohen–Domanskaya arXiv:1710.01783, §2.5 (especially the formula following Lemma II.2.5.1), already explicitly proves per(A)=det(A)^2 per(A^-1) in characteristic 3. Thus the mod3 component below is prior; exact source/current phrase and permanent+Arf searches did not locate this mod8 result or full mod24 result.

## Strong universal formula

Let B be integer symmetric with even diagonal and odd determinant, let C=B mod2, and R be any integer symmetric **zero-diagonal** lift of C^-1. Then
    per(B) = det(B) det(R) (mod 8).                      (U)

C is invertible alternating over F2, so its size n=2m is even and C^-1 is alternating too: x^T C^-1 x=(C^-1 x)^T C(C^-1 x)=0. Let q_C(x)=sum_{i<j}C_ij x_i x_j, the unique quadratic refinement of C taking zero at all standard basis vectors. Also define q_B(x)=sum_{i<j}C_ij x_i x_j + sum_i (B_ii/2 mod2)x_i^2. Let E(C) be the parity of choices of one undirected simple cycle of length a positive multiple of 4, together with a perfect matching of the complement, all along 1-edges of C. The core fact is
    E(C) = Arf(q_(C^-1)).                                 (E)

### A. Cycle expansion

For any such B, independently reverse every cycle of length at least 3 in a permutation term. Each orbit has multiplicity 2^l where l is the number of long cycles, and all weights are the same. A term with f fixed points gets a further factor 2^f from the even diagonal. If l+f≥2, its contribution to per(B)−(−1)^m det(B) is zero mod8: a sign difference is either 0 or twice the orbit weight, which is a multiple of 4. The case l+f=0 is a perfect matching with exactly the normalized determinant sign. The case of one fixed point and no long cycle is impossible because n is even. If l=1,f=0, the long cycle has even length 2r; its normalized determinant sign is (−1)^(r−1) (there are m−r transpositions and its own sign is −1). Hence only length divisible by 4 contributes a difference, exactly 4 times its weight modulo 8, which depends only on C. Therefore
    per(B) = (−1)^m det(B)+4 E(C) (mod 8).               (A)

### B. Quadratic Gauss sign and integral determinant

For a nonsingular quadratic refinement q on an alternating F2-space of dimension 2m, define Arf(q) by sum_x (−1)^q(x) = 2^m (−1)^Arf(q). The formula exists because splitting off any nonsingular 2-space for the polar form gives an orthogonal direct sum of binary planes; on a plane xy+a x^2+b y^2 the four signs sum to 2(−1)^(ab). This also proves invariance under coordinate changes and additivity on orthogonal sums.

Odd pivot elimination on B over Z/8Z decomposes B by congruence into 2×2 blocks [[2a,p],[p,2b]] with odd p. Indeed some off-diagonal entry is odd, use that principal 2×2 block (det odd) and Schur eliminate its cross block by a determinant-one triangular change; the next block has even diagonal since the full congruence preserves alternating parity and is again invertible, so repeat. Congruences by invertible matrices preserve determinant mod8 (every odd unit has square 1), and preserve the isometry type of q_B over F2, since q_B is the reduction of (x^T B x)/2 with coefficients interpreted modulo 2. Each normalized 2×2 determinant is p²−4ab≡1+4ab mod8. Thus
    (−1)^m det(B) = 1+4 Arf(q_B) (mod 8).                (B)
The same holds for R, with q_R=q_(C^-1) because R has zero diagonal.

### C. Schur-pivot induction for (E)

When n=0, E=Arf=0. For n>0 permute indices simultaneously to make C_12=1. Write its first two cross columns as u,v, and its bottom block as W. In what follows u,v also denote their 0/1 integer lifts. Let D be any even-diagonal symmetric integer lift of S=W+uv^T+vu^T over F2; S is the binary Schur complement of the first alternating plane and is invertible. Put P=S^-1, which is symmetric alternating, and let
    B = [[0, 1, u^T], [1, 0, v^T], [u, v, D+uv^T+vu^T]] .
It is an even-diagonal integer lift of C, and det B=−det D exactly by Schur complement. The even n−2 lower block can be empty.

Denote the lower index set by L and R0=B−diag(0_(2×2),D). Thus R0=ab^T+ba^T for a=(0,1,u), b=(1,0,v). Expand per(B) by the lower rows and columns served by D: for each I,J⊆L with |I|=|J|=k, the contribution is
    per(D[L\I,L\J]) T(I,J),
where T(I,J) is the permanent of the (k+2)×(k+2) submatrix of R0 on rows {1,2}∪I and columns {1,2}∪J. Define u_K=product_{i∈K}u_i, v_K similarly, and α_I^s=sum_{K⊆I, |K|=s}u_K v_(I\K). Each row/col incident with first two vertices forces one a and one b; choosing s a-factors among the lower rows forces k−s a-factors among lower columns. Pairing opposite factor types then gives exactly
    T(I,J) = sum_{s=0}^k (s+1)! (k−s+1)! α_I^s α_J^(k−s).

Here are all contributions mod8, each computed independently:
* k=0: per(D).
* k=1: T({i},{j})=2(u_i v_j+v_i u_j). For i=j, T=4u_i v_i and the complementary D principal submatrix has odd size and alternating reduction, so its permanent is even. For i≠j, pair terms (i,j) and (j,i) by symmetry to get 4(u_i v_j+v_i u_j) times per(D[L\{i},L\{j}]) modulo 2. In characteristic 2 permanent equals determinant; Jacobi complementary minor identity and det(S)=1 give determinant P_{ji}. Therefore the net is 4u^T P v (over F2 in coefficient).
* k=2: T=6(α_I^2α_J^0+α_I^0α_J^2)+4α_I^1α_J^1. For I=J, write I={i,j}; its coefficient divided by 4 mod2 is u_Iv_I+u_i v_j+u_j v_i. The corresponding complementary minor is det P[I,I]=P_ij. For I≠J, pair transpose terms; the α^1 part vanishes and 6 doubles to 12≡4, producing coefficient u_Iv_J+v_Iu_J for the unordered pair, with det P[J,I]. Thus k=2 contributes 4u^TPv+4 sum_{I,J two-sets}u_I v_J det P[J,I]. First part cancels k=1 modulo 8, so only the sum remains.
* k=3: only s=1,2 have nonzero coefficients mod8, and they are both 4 modulo 8. Off-diagonal pairs cancel, and on the diagonal the two equal terms cancel. (Alternatively the odd complementary principal D minor is even.)
* k=4: only s=2 survives, coefficient 3!3!≡4. Off-diagonal pairs cancel; on I=J the coefficient is (α_I^2)^2=α_I^2 mod2. The corresponding complementary principal minor is det(P[I,I])=pf(P[I,I])²=pf(P[I,I]) in F2. This yields 4 sum_{I,J disjoint two-sets}u_Iv_J pf(P[I∪J,I∪J]).
* k≥5: at least one of s+1,k−s+1 is ≥4, and its factorial is divisible by 8. All vanish.

In the remaining k=2 sum plus k=4 sum, write P_I=P_ij if I={i,j}. If I=J then det P[J,I]=P_I²=P_IP_J. If |I∩J|=1, the diagonal zero gives det P[J,I]=P_IP_J. If disjoint, the 2×2 determinant consists exactly of the two crossed terms of pf(P[I∪J]); adding the Pfaffian leaves P_IP_J. Thus
    per(B)=per(D)+4 q_P(u) q_P(v) mod8.
Because det B=−det D, normalized determinant terms in (A) match for B and D. We conclude
    E(C)=E(S)+q_P(u)q_P(v) in F2.

For the Arf side, the Schur block factorization of C gives the polar matrix C^-1 as the pullback of J_2⊕P along (a,b,z)↦(a,b,z+v a+u b). Explicitly this follows from C=L0(J_2⊕S)L0^T with L0 lower unit block triangular and lower-left columns v,u. The quadratic q_(C^-1) is therefore
    ab+q_P(z+va+ub)+q_P(v)a^2+q_P(u)b^2 :
the polar form is correct and the two extra square terms ensure it vanishes on the axis vectors, as required. Making the invertible substitution z'=z+v a+u b separates the bottom quadratic and the top plane, with Arf sum Arf(q_P)+q_P(u)q_P(v). This is exactly the E recurrence, proving (E). All complementary determinant uses above are Jacobi's minor identity over F2 (signs vanish), including empty matrices.

### D. Conclusion of (U), then original mod8 and mod24

Let U=(−1)^m det B and V=(−1)^m det R, both 1 mod4 by (B). By (A),(E),(B),
    per(B)≡U+V−1≡UV=det B det R mod8,
since (U−1)(V−1) is divisible by 16. For M symmetric zero-diagonal and invertible mod8 take B a symmetric integer lift of M^-1 with even diagonal (it is automatically even modulo 2), and R=M. Formula (U) gives per(M^-1)≡1 mod8. Also applying (U) itself to M gives per(M)≡1 mod4, since the normalized determinant factors are both 1 mod4. Hence 2per(M)+per(M^-1)−3≡0 mod8.

For the independent mod 3 piece, the already-known identity per(A^-1)=per(A) over F3 (below) gives 2per(M)+per(M^-1)−3≡0 mod3. Chinese remaindering establishes the full modulo 24 assertion.

Standalone proof of prior char-3 identity: act by linear substitutions on F3[x_1,...,x_n]/(x_i^3); Frobenius ensures ideal preservation, so an invertible matrix gives an automorphism. The top monomial ∏x_i² is fixed: check elementary row operations (permutation, nonzero scalar, and transvection; x_i² multiplied by a scalar square; nontrivial transvection cross-terms vanish when multiplied by the other variable's square). These generate GL_n(F3). Thus the top-coefficient pairing on degree n is invariant. In the monomial basis, x_1...x_n pairs with itself to 1 and with every other monomial to 0. Its diagonal coefficient under A is per(A), and by invariance it equals the diagonal coefficient under A^-1. This reproves the needed F3 specialization of the cited paper.

### E. Failure with even diagonal, and exact replacement

The 2×2 M=[[2,3],[3,2]] has determinant −5, unit modulo 24. Both per(M) and per(M^-1) are 13 mod24, the latter because per(M^-1)=13/25 and 25≡1 mod24. Consequently per(M^-1)≡5 mod8, and 2per(M)+per(M^-1)−3≡12 mod24. So both extended assertions fail. Formula (U) gives instead the exact condition for either extended property (second assuming invertibility mod24):
    per(M^-1) ≡ det(M−diag(M)) / det(M) (mod 8).
Indeed M−diag(M) is a zero-diagonal lift of the parity inverse of B, and per(M)≡1 mod4 always for symmetric even-diagonal odd-determinant M.

### F. Independent arithmetic replay checks (proof does not rely on tests)
Determinants reduced modulo 8 by Gaussian elimination with odd pivots. Per modulo m by subset DP: set F(empty)=1, then F(S)=sum_{j∈S} A_{|S|,j}F(S−{j}) mod m. Tested formula (U) on symmetric even-diagonal and weighted loopless samples, with odd determinant. Seed 86728829, output update st=(1664525*st+1013904223) mod 2^32; fill upper triangle from high 16 bits mod 24, diagonal 0 for even-numbered r and twice mod12 for odd r. For each dimension n=2,4,...,12 1400 trials, counts [all odd-det passing U, weighted loopless passing inverse mod8, weighted loopless passing inverse mod24] are {"2":[696,349,238],"4":[622,302,196],"6":[608,299,196],"8":[603,292,190],"10":[607,299,181],"12":[595,288,185]}. Inverse mod8 starts with inverse mod2 and lifts by X←X(2I−MX) twice; CRT chooses the lift agreeing with exact Gaussian inverse mod3. Multiplied each candidate inverse by M to verify identity independently before permanent checks. Exact nontrivial example: M=[[0,2,18,5],[2,0,5,5],[18,5,0,16],[5,5,16,0]] and its inverse mod24 is [[8,16,21,19],[16,0,19,18],[21,19,4,2],[19,18,2,0]], determinant is 1 mod8 and 1 mod3, and per(M)≡per(M^-1)≡9 mod24, so the expression shifted by −3 equals 24 modulo24. All 0/1 loopless matrices on 2/4/6 vertices had also been checked, but the proof handles arbitrary size and weights.
