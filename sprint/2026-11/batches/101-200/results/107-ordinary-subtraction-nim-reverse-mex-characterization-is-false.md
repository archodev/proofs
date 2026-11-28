# Ordinary subtraction Nim reverse-mex characterization is false

**Primary source:** [Original problem](https://arxiv.org/html/2605.14321v1).

**Verified scope:** Conjecture 1 fails for subtraction set {3,6,10}; the modulus condition holds nonvacuously and exact ordinary reverse mex fails at 5.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Counterexample to the reverse-mex characterization in ordinary subtraction Nim

Full negative answer to [Larsson–Manabe–Miyadera arXiv:2605.14321v1, Conjecture 1](https://arxiv.org/html/2605.14321v1#S4.SS1), distinct from Conjecture 2 (additive ordinary sets, public prior) and Conjecture 3 (pass variant). In their Definition 8, reverse-mex is the identity at all nonnegative heaps, not only in the eventual periodic tail; Fig. 1 and theorem use that same scope. The proposed condition (a) holds nonvacuously but does not imply reverse mex.

Consider subtraction set S={3,6,10}, no pass. Each value is mex of the legal predecessor values, with no moves omitted except at negative positions. The prefix through position 11 and one 13-period beginning at position 12 are:
```
x=0..11: 0 0 0 1 1 1 2 2 2 0 3 3
x=12..24: 1 0 0 2 1 1 0 2 2 1 0 3 2
```
A direct forward recurrence verifies these and the window at 25..34, which equals 12..21. Maximum move 10 means the two length-ten states are identical; determinism proves exact period 13 from 12 forward. Equivalently check one full window of the printed period. In the source's notation take q=11,p=13. Because 3 is coprime to 13, every modular residue queried by stepping backwards by 3 reaches a loss without exception.

The losses as actual heaps, from the prefix and one complete tail period, are w = 0,1,2,9,13,14,18,22. In that order the least positive number of backward steps of size 3 to a modular loss is 4,3,2,3,4,3,3,3 (use the tail representative in [12,24], as Definition 12 prescribes). The only relevant representatives with even distance at least four are w=0 and 13. For both, the value at w+s3−s1=w+7 modulo period is 2, whereas the value at w+s3−3s1=w+1 modulo period is 0. Thus every required implication of (a) holds, including infinitely many tail representatives w=13+13j.

Reverse mex fails at heap x=5: ordinary Grundy G(5)=1, while the three forward values G(8),G(11),G(15) are 2,3,2 and have mex 0. This does not refute a conjecture restricted to eventual tail reverse mex, which is not what Definition 8 or Conjecture 1 state. Targeted priority found the separate exact prior for Conjecture 2, no exact prior for this characterization or example.
