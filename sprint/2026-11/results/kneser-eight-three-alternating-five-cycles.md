# Kneser graph KG(8,3) refutes both extreme five-cycle orientations

**Verified complete negative answers** to Almási–Simonyi [arXiv:2508.18487v1, §5](https://arxiv.org/html/2508.18487v1#S5), Question 2 and the separately stated specific first sentence of Question 1. The broader classification of all \(k\) in the follow-up sentence of Question 1 remains open here.

**Theorem.** Every orientation of \(\mathrm{KG}(8,3)\) has both an alternating and a nonalternating shortest odd cycle, in both cases of length five. In particular:
- One cannot orient this Kneser graph such that all of its shortest odd cycles are alternating (the universal Question 2 is false).
- One cannot orient this graph to avoid alternating odd cycles at all. By the equivalence given immediately after Proposition 3 in the authors' paper, there is no \(m\) with \(\mathrm{KG}(8,3)\to S_m\) (negative answer to the independent first sentence of Question 1). This actually rules out avoiding just its alternating cycles of length five.

## Exact certificate encoding

Vertices are the 56 triples of \(\{0,\ldots,7\}\), lexicographically ordered. The 280 edges are disjoint pairs. Three pairwise disjoint triples would require nine ground elements, so there are no triangles. Enumerating five-cycles by starting at their smallest vertex and selecting the traversal with its second vertex less than its last gives exactly 5040, proving odd girth five.

For each graph edge \(ij\) with \(i<j\) use one Boolean \(x_{ij}\) indicating direction from \(i\) to \(j\). Recording directions along a fixed traversal of a five-cycle gives five bits \(b_0,\ldots,b_4\). The vertex between traversal edges \(i-1\) and \(i\) has one incoming and one outgoing edge iff \(b_{i-1}=b_i\). Thus the cycle is alternating exactly when there is one cyclically consecutive equal pair. Of the \(2^5=32\) bit strings, 10 have that property (choose the equal pair and the direction of one edge); the other 22 do not.

For each forbidden local string add the single disjunction false precisely on that string. In force mode, for each five-cycle forbid the 22 nonalternating strings; in avoid mode forbid the 10 alternating strings. The two resulting DIMACS CNFs have respectively 110,880 and 50,400 distinct clauses. Every orientation is a Boolean assignment and vice versa, and satisfiability means exactly that every five-cycle is of the desired type.

Both proofs below are certified against that CNF by **reverse unit propagation (RUP)**. Each proposed added clause is implied by the clauses already established because adding the negations of all its literals forces a contradiction by unit propagation. The checker independently verifies this for every step, up to and including the empty clause. It does not implement or assume any more permissive RAT step, and ignores all delete lines; keeping implications only makes subsequent RUP tests easier and sound. Initial certificate clauses are checked one-by-one against the generated graph CNF under a single bijective variable relabeling; the clause numbering used by this proof generator is first-occurrence order, which the checker verifies explicitly. No trust is placed in the solver's reported verdict. The two watched-literal implementation only assigns a literal when its clause has all others false; in particular a bug that fails to propagate a unit can only reject a correct proof, not justify premature acceptance as long as every assignment has that checked basis (the exact maintained watch invariants are visible below).

## Replay

Save the following two source blocks as kg83_generate.py and kg83_verify.cpp in the same working directory. A system libz3.so.4 is needed only for generating the candidate proof; the C++ checker uses only the standard library. To check an existing proof file instead, run the generator with the additional option --only-cnf. With this system's library, both generate and check in seconds:


```sh
g++ -O3 -std=c++17 kg83_verify.cpp -o kg83_verify
for mode in force avoid; do
  python3 kg83_generate.py "$mode"
  ./kg83_verify "kg83-$mode.cnf" "kg83-$mode.drat"
done
sha256sum kg83-{force,avoid}.{cnf,drat}
```

Observed clean execution, exit code 0:

```text
force 110880 unsat
VERIFIED UNSAT: 147241 RUP additions, 147622 deletions ignored
avoid 50400 unsat
VERIFIED UNSAT: 46875 RUP additions, 46323 deletions ignored
3fc7e720938df77fb4b90823466fb633f95a6d6a279e4d11938719c2ac09ad78  kg83-force.cnf
fc99236005ea9b731aa43cb0d44350a5a35cd5d2cba966904c3167ca65efbab0  kg83-force.drat
58f24bf2d9221c9bcd62d9e48a453e820ec6ad422089b4ef827a957f2de2c4c2  kg83-avoid.cnf
afb056e9ab44c94f5912b79d8bca8302bd7417c2217eea3af3be8b17c59b8cb7  kg83-avoid.drat
```

An exact re-run with a different library can yield a different proof; a proof is acceptable only when the corresponding RUP replay succeeds. These source blocks and hashes preserve exact reproducibility without storing uncompressed multi-megabyte trace bodies in this note.

## Source and priority

The one arXiv version, posted 25 August 2025, explicitly asks both questions. The authors' Theorem 19 treats the balanced-ratio parameter pairs only. They explicitly state in the paragraph before Question 1 that the next four-chromatic case KG(8,3) was unknown. Their established negative case KG(6,2) is a different graph (it has triangles). Exact searches with the arXiv ID, paper title, names, KG(8,3), symmetric shift graph and alternating shortest odd cycles found the preprint and public indexing pages, but no exact later resolution. The authors' shorter Eurocomb 2025 abstract is separately catalogued and the arXiv version is its extended source; no claim that current search exhausts all publications. The earlier MO339826 asks for general avoidance conditions, already handled by the authors' cited directed-local-chromatic characterization, not this specific unsolved graph or the opposite all-shortest-cycle orientation.

### kg83_generate.py

```python
#!/usr/bin/env python3
"""Generate the labelled graph, CNFs, and candidate proof logs."""
from itertools import combinations, product
from pathlib import Path
import ctypes as ct
import sys

mode = sys.argv[1]
assert mode in ("force", "avoid")
base = f"kg83-{mode}"
V = [frozenset(x) for x in combinations(range(8), 3)]
E = [(i,j) for i,j in combinations(range(len(V)),2) if V[i].isdisjoint(V[j])]
G = [set() for _ in V]
e = {}
for t,(i,j) in enumerate(E,1):
    G[i].add(j); G[j].add(i)
    e[i,j] = t; e[j,i] = -t

def cycles(p):
    if len(p) == 5:
        if p[0] in G[p[-1]] and p[1] < p[-1]:
            yield p
        return
    for j in sorted(G[p[-1]]):
        if j > p[0] and j not in p:
            yield from cycles(p+[j])

C = [p for i in range(len(V)) for p in cycles([i])]
assert (len(V),len(E),len(C)) == (56,280,5040)
assert all(not (G[i] & G[j]) for i,j in E)
clauses = set()
for p in C:
    for b in product((0,1), repeat=5):
        alternating = sum(x == y for x,y in zip(b,b[1:]+b[:1])) == 1
        if alternating == (mode == "force"):
            continue
        # e[i,j] true means arrow i -> j. Forbid traversal bit pattern b.
        clause = [(-1)**a * e[i,j] for i,j,a in zip(p,p[1:]+p[:1],b)]
        clauses.add(tuple(sorted(clause,key=abs)))
clauses = sorted(clauses)
assert len(clauses) == (110880 if mode == "force" else 50400)
Path(base+".cnf").write_text(
    f"p cnf {len(E)} {len(clauses)}\n" +
    "".join(" ".join(map(str,C))+" 0\n" for C in clauses)
)

if "--only-cnf" in sys.argv:
    sys.exit(0)

# Z3 is used as an untrusted proof generator, not a checker.
L = ct.CDLL("libz3.so.4")
def wrap(fn,result,*arguments):
    f = getattr(L,fn)
    f.argtypes = arguments
    f.restype = result
    return f

p = ct.c_void_p
s = ct.c_char_p
config = wrap("Z3_mk_config",p)()
ctx = wrap("Z3_mk_context",p,p)(config)
def lit(a):
    return f"x{a}" if a > 0 else f"(not x{-a})"

S = ["(set-option :timeout 120000)",
     f'(set-option :sat.drat.file "{base}.drat")',
     "(set-option :sat.drat.binary false)"]
S += [f"(declare-const x{i} Bool)" for i in range(1,len(E)+1)]
S += ["(assert (or "+" ".join(map(lit,C))+"))" for C in clauses]
S += ["(check-sat-using sat)"]
out = wrap("Z3_eval_smtlib2_string",s,p,s)(ctx,"\n".join(S).encode()).decode()
print(mode, len(clauses), out.strip())
assert out.strip() == "unsat"
```

### kg83_verify.cpp

```cpp
#include <algorithm>
#include <cstdlib>
#include <fstream>
#include <sstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

// Unit propagation with watched literals. Clauses are never deleted.
struct Checker {
    int n;
    vector<vector<int>> clauses, watch;
    vector<signed char> val;
    vector<int> trail, units;
    Checker(int n):n(n),watch(2*n+1),val(n+1){}
    int get(int l) const { return l>0 ? val[l] : -val[-l]; }
    int index(int l) const { return n+l; }
    bool put(int l) {
        if (get(l)) return get(l)>0;
        val[abs(l)] = l>0 ? 1 : -1;
        trail.push_back(l);
        return true;
    }
    void add(vector<int> c) {
        // Normalize duplicates; the given certificates do not need them.
        vector<int> seen(n+1);
        vector<int> a;
        for (int l:c) {
            if (seen[abs(l)] == -l) return; // Tautology, irrelevant.
            if (!seen[abs(l)]) a.push_back(l);
            seen[abs(l)] = l;
        }
        int j = clauses.size();
        clauses.push_back(a);
        if (a.size()<2) units.push_back(j);
        else { watch[index(a[0])].push_back(j); watch[index(a[1])].push_back(j); }
    }
    bool rup(const vector<int>& c) {
        trail.clear();
        fill(val.begin(),val.end(),0);
        for (int j:units)
            if (clauses[j].empty() || !put(clauses[j][0])) return true;
        for (int l:c) if (!put(-l)) return true;
        for (size_t p=0;p<trail.size();p++) {
            int l = -trail[p]; // This literal just became false.
            auto &w = watch[index(l)];
            for (size_t q=0;q<w.size();) {
                int j = w[q];
                auto &a = clauses[j];
                if (a[0]!=l) {
                    if (a[1]!=l) throw runtime_error("inconsistent watch");
                    swap(a[0],a[1]);
                }
                if (get(a[1])>0) { q++; continue; }
                size_t z=2;
                while (z<a.size() && get(a[z])<0) z++;
                if (z<a.size()) {
                    swap(a[0],a[z]);
                    watch[index(a[0])].push_back(j);
                    w[q]=w.back(); w.pop_back();
                } else {
                    if (!put(a[1])) return true;
                    q++;
                }
            }
        }
        return false;
    }
};

vector<int> parse(const string& line,int n) {
    istringstream in(line);
    vector<int> c;
    int l;
    while (in>>l) {
        if (!l) {
            string extra;
            if (in>>extra) throw runtime_error("unexpected extra token");
            return c;
        }
        if (l < -n || l > n) throw runtime_error("variable out of range");
        c.push_back(l);
    }
    throw runtime_error("missing zero terminator");
}

int main(int argc,char **argv) {
    if (argc!=3) throw runtime_error("usage: verifier INPUT.cnf PROOF.drat");
    ifstream cnf(argv[1]), proof(argv[2]);
    string a,b,p,f;
    int n,m;
    if (!(cnf>>p>>f>>n>>m) || p!="p" || f!="cnf" || n<=0 || m<=0 || !proof)
        throw runtime_error("bad input");
    getline(cnf,a);
    Checker c(n);
    vector<int> map(n+1);
    int next=0;
    for (int j=0;j<m;j++) {
        if (!getline(cnf,a) || !getline(proof,b) || b.rfind("i ",0)!=0)
            throw runtime_error("bad input line");
        auto C=parse(a,n);
        auto B=parse(b.substr(2),n);
        // Z3 assigns IDs in the order of first occurrence in the formula,
        // and sorts each output input clause by internal absolute ID.
        for (int& l:C) {
            if (!map[abs(l)]) map[abs(l)] = ++next;
            l = l>0 ? map[l] : -map[-l];
        }
        sort(C.begin(),C.end(),[](int x,int y){ return abs(x)<abs(y); });
        if (C!=B) throw runtime_error("input does not match up to relabelling");
        c.add(B);
    }
    if (next!=n || getline(cnf,a)) throw runtime_error("bad variable or clause count");
    long added=0, deleted=0;
    while (getline(proof,b)) {
        if (b.empty()) continue;
        if (b.rfind("d ",0)==0) { deleted++; continue; }
        auto B=parse(b,n);
        if (!c.rup(B)) throw runtime_error("addition is not implied by unit propagation");
        added++;
        if (B.empty()) {
            cout<<"VERIFIED UNSAT: "<<added<<" RUP additions, "<<deleted<<" deletions ignored\n";
            return 0;
        }
        c.add(B);
    }
    throw runtime_error("proof lacks final empty clause");
}
```

## Solver-free replay: archived smaller counterexamples (archived proof bytes)

There are two explicit induced subgraphs of KG(8,3) already carrying the two obstructions: force mode needs only 36 vertices, 119 edges, 578 five-cycles; avoid mode needs 39 vertices, 138 edges, 835 five-cycles with the listed lexicographic triple indices in the script. They need not be the same subgraph. Restricting any orientation of KG(8,3) to the relevant subgraph preserves all five-cycle statuses, so both certificates imply the original two negative results without the full-sized run.

The **actual proof traces** (RUP additions only, gzip then base64) are stored in the five files in [replay](../replay/):
- kg83-force-small-rup-gzip-p1.b64
- kg83-force-small-rup-gzip-p2.b64
- kg83-force-small-rup-gzip-p3.b64
- kg83-avoid-small-rup-gzip-p1.b64
- kg83-avoid-small-rup-gzip-p2.b64

Concatenate each mode's parts in numerical order into one file named kg83-MODE-small-rup-gzip.b64. Do not copy the filenames or metadata into the files; added whitespace within the base64 does not affect decoding. The Python script below uses only the standard library. It independently generates the smaller subset's CNF from the listed vertex triples, and then prefixes its correctly relabelled initial clauses to the recorded RUP additions. Use the same C++ checker from the main proof; neither Z3 nor another SAT solver participates in this replay:

```sh
g++ -O3 -std=c++17 kg83_verify.cpp -o kg83_verify
for mode in force avoid; do
  python3 kg83_small_replay.py "$mode"
  ./kg83_verify "kg83-$mode-small.cnf" "kg83-$mode-small.rup"
done
```

Exact result (both exit 0):
```text
VERIFIED UNSAT: 17699 RUP additions, 0 deletions ignored
VERIFIED UNSAT: 9569 RUP additions, 0 deletions ignored
```

SHA-256 checks (compressed after base64 decoding):
```text
eabd0e4db39a237a17c196c23c4337c38533d3c97db8f7d97eacebfb624a8414  kg83-force-small.cnf
2e15885245d85ff60c2a34db35b09af50f7d74712d9900ccb0d1aa106de8bd5b  kg83-force-small.rup.gz
d6f0ee2649ea29711f373129f9d39479a7f890fe818a5b6cb8e8a499f4a9cb82  kg83-avoid-small.cnf
ea21a463f8cbcd244c57980d084533d7e19521f71772a28e327ccbdd4e582c39  kg83-avoid-small.rup.gz
```

### kg83_small_replay.py

```python
#!/usr/bin/env python3
import base64
import gzip
from itertools import combinations,product
from pathlib import Path
import sys

mode = sys.argv[1]
selection = {
    'force': (2,3,4,5,6,7,9,10,12,13,14,15,16,18,21,22,23,25,28,29,31,32,34,35,37,38,39,41,42,46,47,48,49,50,53,54),
    'avoid': (1,2,3,4,5,7,8,9,10,11,13,14,15,16,18,19,22,24,25,27,28,32,33,34,35,36,37,38,39,41,42,43,45,46,47,48,49,52,53)
}[mode]
base = f'kg83-{mode}-small'
full = list(combinations(range(8),3))
V=[frozenset(full[i]) for i in selection]
E=[(i,j) for i,j in combinations(range(len(V)),2) if not V[i]&V[j]]
G=[set() for _ in V]; edges={}
for t,(i,j) in enumerate(E,1):
    G[i].add(j); G[j].add(i)
    edges[i,j]=t; edges[j,i]=-t
def cycles(path):
    if len(path)==5:
        if path[0] in G[path[-1]] and path[1] < path[-1]:
            yield path
        return
    for j in sorted(G[path[-1]]):
        if j>path[0] and j not in path:
            yield from cycles(path+[j])
K=[q for i in range(len(V)) for q in cycles([i])]
assert (len(V),len(E),len(K)) == ((36,119,578) if mode=='force' else (39,138,835))
C=set()
for q in K:
    for b in product((0,1),repeat=5):
        alternating = sum(x==y for x,y in zip(b,b[1:]+b[:1]))==1
        if alternating == (mode=='force'):
            continue
        C.add(tuple(sorted(((-1)**a*edges[i,j] for i,j,a in zip(q,q[1:]+q[:1],b)),key=abs)))
used=sorted({abs(v) for c in C for v in c})
rv={v:i for i,v in enumerate(used,1)}
C=[tuple(rv[c] if c>0 else -rv[-c] for c in clause) for clause in sorted(C)]
assert len(C)==(12716 if mode=='force' else 8350)
def line(clause):
    return ' '.join(map(str,clause))+' 0\n'
Path(base+'.cnf').write_text(f'p cnf {len(used)} {len(C)}\n'+''.join(map(line,C)))

# Produce initial i lines in the independently checked proof-export labeling.
order={}
I=[]
for c in C:
    row=[]
    for x in c:
        y=order.setdefault(abs(x),1+len(order))
        row.append(y if x>0 else -y)
    I.append('i '+line(sorted(row,key=abs)))
archive=Path(f'kg83-{mode}-small-rup-gzip.b64').read_bytes()
added=gzip.decompress(base64.b64decode(archive)).decode('ascii')
Path(base+'.rup').write_text(''.join(I)+added)
```
