# Sun C5.1 remaining totient and square clauses

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S5).

**Verified scope:** Full C5.1(ii) and (iii) using parity circulants; algebraic implications on composite and prime moduli separated.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun's truncated Jacobi determinant: the totient and square clauses

**Claim.** The unproved clauses (ii) and (iii) of Sun [arXiv:2405.03626v8, Conjecture 5.1](https://arxiv.org/html/2405.03626v8#S5) hold: for positive N≡3 mod 4, φ(N)/2 divides D_N=det[( (j+k)(j+2k) / N )]_{2≤j,k≤N−2}; if N≡3 mod 8 then D_N=(φ(N)/2)x² for an integer x. One proof bundle. Clause (i) is already Li–Yan [arXiv:2608.08509](https://arxiv.org/abs/2608.08509), explicitly excluding these two clauses; their theorem and the 2018 Krachun–Petrov–Sun–Vsemirnov result on full/untrimmed matrices are distinct. Exact conjecture, original statement, title, MathDB and targeted current prior searches did not identify a prior proof of these two clauses; negative scan not a proof of priority.

## Composite N

If N has a repeated prime factor, then the full N×N matrix indexed by all residues has rows determined only by residue modulo rad(N), hence rank ≤rad(N)≤N/3<N−3 for N≥9. If N is squarefree composite and ≡3 mod 4, choose p≡3 mod 4 dividing N and put q=N/p. Then q≡1 mod 4 and q≥5. CRT makes the original full matrix, over Q up to permutations, a Kronecker product of the full p and q matrices. The p-matrix has nontrivial kernel: take v(k)=χ(k), χ=(·/p), with χ(0)=0. For j≠0 the product of row j with v equals χ(j) times Σ_t χ(t(1+t)(1+2t)); for j=0 it is χ(2)Σ_k χ(k)=0. In the first sum the substitution t↦−1−t negates t(1+t)(1+2t), so that sum is zero because χ(−1)=−1. The full N-matrix thus has rank ≤(p−1)q≤N−5, so deletion of three rows and columns gives D_N=0. This handles all composite cases. At p=3 the empty determinant is 1 and φ(3)/2=1, so assume the prime p>3 below.

## Prime p≡3 mod 4: split into two circulants

Let m=(p−1)/2 be odd, H the subgroup of nonzero squares, f(t)=χ((1+t)(1+2t)), and g_±(t)=f(t)±f(−t) for t in H. Every nonzero residue occurs uniquely in H or −H since −1 is nonsquare. The retained rows and columns g∈F_p*∖{±1} therefore split into H∖{1} and its negative. When acting on vectors even or odd under j↔−j, the matrix becomes the direct sum over Q of the principal minors at H∖{1} of the two circulants C_±=[g_±(k/j)]_{j,k∈H}. No factor of two enters a similarity calculation. Thus D_p=Δ_+Δ_−, with Δ_± their (1,1) cofactors.

Put L=χ(2) and c=2L∈H, since χ(L)=L. Reciprocity f(1/(2t))=L f(t) follows by factoring the denominator 2t². For L=1, g_±(1/(ct))=g_±(t). For L=−1, f(1/(ct))=−f(−t), f(−1/(ct))=−f(t), so g_−(1/(ct))=g_−(t) and g_+(1/(ct))=−g_+(t). Choose a∈H with a²=c^(-1), possible because H is odd. Replacing g(t) by h(t)=g(at) effects a row shift of its circulant, and h(t^(-1))=±h(t) with the preceding sign. In particular the shifted C_− is symmetric for either p residue, and the shifted C_+ is skew-symmetric when L=−1.

These shifts preserve every cofactor of C_−; they also preserve every cofactor of C_+ when L=−1. For C_− the row sums are Σ_t χ(t)f(t)=0 by the cubic involution above, and the column sums coincide. For C_+ when L=−1 the shifted matrix is skew-symmetric with constant row/column sums; the sum is zero, and same for the unshifted matrix. An m×m zero-row-and-column-sum matrix has adjugate either zero if rank<m−1 or a scalar multiple of the all-ones matrix by the left/right kernel identities at rank m−1. Every row permutation given by multiplication in odd-order H has sign +1 and preserves the all-ones vector, so the adjugate is unchanged. This proves the cofactor claims regardless of additional zero eigenvalues. When L=−1 the cofactor of shifted C_+ is the determinant of an even-dimensional integral skew-symmetric matrix and therefore a square of an integer Pfaffian.

## Cofactor of odd symmetric circulant with zero row sums

Order the rows of shifted C_− by powers of a generator of H. Its symmetric integral coefficients give the Laurent polynomial ĥ(z)=h(1)+Σ_{j=1}^{(m−1)/2} h(generator^j)(z^j+z^(−j)), whose value at 1 is zero. It lies in Z[z+z^(-1)] and is therefore divisible there by z+z^(-1)−2. Let ĥ(z)=(2−z−z^(-1)) R(z+z^(-1)), with R∈Z[x]. Its eigenvalues are ĥ(ζ^j), 0≤j<m at a primitive m-th root ζ. Since the kernel contains ones and the adjugate scalar is Δ_−, the product of the m−1 nontrivial Fourier eigenvalues is mΔ_− (derive by adding J/m, or zero on both sides if additional zeros). Those eigenvalues occur in equal reciprocal pairs. Taking one from each pair yields
  ∏_{j=1}^{(m−1)/2} ĥ(ζ^j)
    = m ∏_{j=1}^{(m−1)/2} R(ζ^j+ζ^(−j)) = m U.
The factor m is ∏_{j=1}^{m−1}(1−ζ^j)=m. The latter product U is an integer because it is a Galois-invariant algebraic integer: every automorphism ζ↦ζ^k permutes unordered nonzero reciprocal exponent pairs, including when m is composite. Consequently mΔ_−=m²U² and Δ_−=mU².

Now D_p=mU²Δ_+ is divisible by m for every p≡3 mod 4. For p≡3 mod 8, L=−1 and the even cofactor Δ_+ is itself an integral square, yielding the desired square statement. All arguments are exact; no bounded enumeration is needed.
