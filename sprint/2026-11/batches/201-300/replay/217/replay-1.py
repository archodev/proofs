from itertools import combinations
S = "ABCD ABDE BDEF BDEG BDEH DEHI CEHI CGHI CGHJ CGHK CFGK CFGL AFGL AFHL AFIL AFIJ AIJK BIJK BJKL EJKL DJKL".split()
assert len(S) == 21 and all(len(set(s)) == 4 for s in S)
E = set()
for i, s in enumerate(S):
    P = set(combinations(sorted(s), 2))
    assert len(P-E) == (6 if i == 0 else 3)
    E |= P
assert len(E) == 66 and len(set(S[4] + S[11] + S[16])) == 12
