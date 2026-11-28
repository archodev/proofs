# Local eventual onto-ness for the conjugate diameter-five rules A and B

**Primary source:** [original statement](https://arxiv.org/html/2610.33131v2#A2).

**Scope:** Appendix B forms A/B are topologically conjugate, and both are locally eventually onto on the full two-sided binary shift. Bundle them politically and mathematically as one counted result.

**Replay:** [063-leo.cpp](../replay/063-leo.cpp). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: complete, exact finite certificates plus an all-cylinder induction.** Source: [Haugland–Larsen–Omland–Rustad, Locally eventually onto cellular automata, arXiv:2610.33131v2, Appendix B](https://arxiv.org/html/2610.33131v2#A2), the three question marks at HTML lines 1056–1058. Denote those rows A, B, C, in order. The domain is the full two-sided binary shift, and LEO means every nonempty open set, equivalently every cylinder with finite specified word, has an iterate equal to the whole shift. All operations in local rules are in F₂. No settlement located from an exact-title and identifier screen; this is not a comprehensive priority claim.

## 1. Factorizations, the middle case, and elementary equivalence

Use D(x)_i=x_i+x_(i+1), let K be global bit complementation, and put

    R_c(x)_i = x_(i+1) + (x_i+c)(1+x_(i+2)+c)(x_(i+3)+c), c=0,1.

Then the three rows are

    A = R_0 D,   B = D R_0,   C = R_1 D,   R_1=K R_0 K.

With y_i=x_i+x_(i+1), for A the factor x₃x₄+(x₃+x₄+1)x₅ is (1+y_(i+2))y_(i+3), giving R_0 D. For C the coefficient x₃x₄+x₃x₅+x₃+x₄x₅ equals y_(i+2)(1+y_(i+3)), and its constant part becomes y_(i+1)+y_(i+2)(1+y_(i+3)), giving R_1 D. For B the two summands are the nonlinear gates in R_0(x)_i and R_0(x)_(i+1), and the linear part is x_(i+1)+x_(i+2), giving D R_0.

Let σ be the shift (σx)_i=x_(i+1). The shift-normalized J_0=σ^(−1)R_0 toggles x_i just when (x_(i−1),x_(i+1),x_(i+2))=(1,0,1), the primitive Patt marker rule. Marked pivots cannot be within distance two of each other, as the respective fixed neighbor bits would contradict. Thus toggling all marked pivots leaves every formerly marked pivot marked. A newly marked pivot would have to be within distance two of some toggled pivot, which remains marked, a contradiction. This proves J_0²=id. Consequently J_1=KJ_0K is also an involution and both R_c are reversible. In particular R_0^(−1) A R_0=B and R_1^(−1) C R_1 = B K (because DK=D). The proof below covers A and C directly, and B follows by topological conjugacy.

The three rows are **pairwise distinct elementary-equivalence classes**, using [Haugland–Omland, Definition 2.10](https://doi.org/10.1007/s12095-025-00848-w): reversal and/or simultaneous complementation of the five inputs, and/or complementation of the output. Encode a truth table as an unsigned integer with its value at the binary input word w in bit w, reading each input word most significant bit first. The minima over the eight transforms are A=0fb24df0, B=0fb43f84, C=17f00fe8 (hexadecimal), verified in the replay. The conjugacy of A/B is **not** an elementary equivalence. In fact all elementary variants are LEO here: local reflection corresponds to topological reflection conjugacy followed by a spatial shift. Spatial shifts commute with these cellular automata and do not affect LEO. Since AK=A and CK=C, pre-complementing those two maps does nothing, and post-complementing changes only the last complement of an iterate: (K A)^t=K A^t, similarly for C. For B, complement on both sides is conjugacy; on the input alone the result B K is conjugate to C; on the output alone K B is conjugate to B K. This accounts for every variant without assuming preservation by elementary equivalence in general.

## 2. Exact finite-word inclusion witnesses

Work first with A or C with the printed unshifted diameter-five windows. For input cylinder [w] fixing a word w of length n≥4 at positions 0 through n−1, the output on positions 0 through n−5 is the forced internal word core(w), of length n−4. The left output ray (indices <0) depends only on the fixed first four input bits and arbitrary left extension; the right ray (indices ≥n−4) only on the fixed last four input bits and arbitrary right extension. The two extensions can be chosen independently, even if the two fixed four-bit blocks overlap, because they share only bits already specified by w.

Compute left-ray languages by a 16-state nondeterministic labelled graph. From state a of four bits, prepend any bit b, move to the first four bits of ba, and use the local output on ba as the edge label. Read labels from the boundary outwards. A subset of states is **universal** if all infinite binary label sequences have a path beginning in it. Equivalently no word takes it to the empty subset under deterministic powerset transitions. One direction is immediate; for the other, arbitrarily long finite paths for any prescribed infinite output yield an infinite path by finite branching. Thus the exact test is reverse reachability from the empty state in the powerset graph (65,536 states). For each initial state a, record every word u of length d≤4 whose labels, read from nearest to farthest, take {a} to a universal subset. We store u physically in left-to-right order, so its labels are processed from its last bit backwards. Denote the list by W(a). The right list is obtained by applying the same procedure to the reflected local truth table and reversing the appropriate boundary and witness words.

For any pair of left and right witnesses u,v, the image of [w] contains a shifted cylinder fixing

    u · core(w) · v.                                                 (1)

Indeed choose the arbitrary remaining left and right output labels and lift them independently by the universally extendible witnesses. This is an inclusion in the actual two-sided image, not merely a finite language test.

## 3. Integer boundary-game certificate for unbounded widths

Fix h≥4. For an h-bit initial prefix p, define V₀(p)=0. Use the exact recurrence

    V_(t+1)(p) = max over a∈{0,1}⁴   min over (u,d)∈W(first four bits of p)
                [d + V_t(u · first (h−d) bits of core(pa))].

The output core(pa) has exactly h bits. For a long known input word w, take p to be its initial h bits and a its next four. The controller chooses the witness u after seeing those bits (the maximization makes the bound uniform). Since the internal core has at least h bits whenever n≥h+4, the expression inside V_t is exactly the next h-bit prefix of the cylinder in (1), regardless of the choice at the right end. Run the same recurrence for the reflected rule to bound the right witness cost. Therefore both boundary strategies can be used simultaneously at every step, even when their input contexts overlap: both contexts are known, and the exterior witnesses are independent. If during the t-step strategy the cylinder's width falls below h+4, it is already shorter than the original long word and we stop. Otherwise cumulative witness lengths at each end are bounded by the two maxima of V_t. Each step loses four fixed core positions at the geometric level, and adds precisely the two witness lengths. The full finite integer calculation gives

| Row | h | t | max left V_t | max right V_t | Net width change |
|---|---:|---:|---:|---:|---:|
| A | 8 | 34 | 46 | 89 | 46+89−136 = −1 |
| C | 10 | 80 | 100 | 219 | 100+219−320 = −1 |

Hence **every** word of length at least 12 for A or 14 for C maps in some positive finite number of steps to an image containing a shorter cylinder. The computation is a uniform boundary game, not a bounded simulation of initial configurations.

## 4. Exact finite base

There are two exact tiers. First certify widths up to 3 for A or 6 for C using direct images of clopen sets, with no bounding approximation. A clopen set specified by a set S of n-bit allowed words first maps under D to the clopen set specified by the n−1-bit derivatives of those words: any derivative sequence extending one such word has a lift matching the original word, because one input bit fixes the entire lift and can be chosen either way. Under the shift-normalized rule J_c D, a word lies in the image exactly when J_c applied to it has the specified derivative block, since J_c is an involution. A collar of n+2 bits suffices to evaluate that n−1-bit block. Trim a leading or trailing bit only when the truth set is independent of that bit. This exact recurrence finds the full space by step 6 for every original cylinder of width ≤3 for A and by step 10 for every width ≤6 for C. Spatial normalization or subsequent reindexing only translates a cylinder and preserves eventual full image because the rules commute with spatial shift.

Next use (1) to mark finite words proved to have full eventual image. Initialize the short exact seeds just described. For lengths 4 through 17, mark a word if some choice of the two witnesses in (1) produces a previously marked word of length at most 17. In-place marking is sound because each new mark refers to an earlier verified one. After six sweeps for A every word of length at most 11 is marked. After seventeen sweeps for C every word of length at most 13 is marked. The potentially larger intermediate words are only used as finite witnesses and need not all be marked. Combined with Section 3, strong induction on cylinder width proves LEO: the image of any long cylinder contains a shorter cylinder, which itself has a full future image. The conjugacy in Section 1 finishes B.

## 5. Standalone exact replay

From this batch directory, run `g++ -O3 -std=c++17 replay/063-leo.cpp -o leo && ./leo`. Keep assertions enabled. It uses only integer and Boolean operations, enumerates every state/extension required by the proof, and asserts all the reported values.

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using Table=array<int,32>;
using Words=array<vector<pair<int,int>>,16>;
int mask(int n){return (1u<<n)-1;}
int reversebits(int x,int n){
    int y=0;for(int i=0;i<n;i++)y=2*y+((x>>i)&1);return y;
}
int R(int x,int c){
    int a=x>>3&1,b=x>>2&1,d=x>>1&1,e=x&1;
    return b^((a^c)&(1^d^c)&(e^c));
}
int ruleB(int x){
    int a=x>>4&1,b=x>>3&1,c=x>>2&1,d=x>>1&1,e=x&1;
    return b^c^(a&(c^1)&d)^(b&(d^1)&e);
}
Table getF(int c){
    Table T{};for(int i=0;i<32;i++)T[i]=R((i^(i>>1))&15,c);return T;
}
Table reflect(Table T){
    Table U{};for(int i=0;i<32;i++)U[i]=T[reversebits(i,5)];return U;
}
int core(const Table& T,int w,int n){
    int y=0;for(int i=n-5;i>=0;i--) y=2*y+T[(w>>i)&31];return y;
}
// From a four-bit state read left output symbols nearest to farthest.
Words witnesses(const Table& T){
    array<array<int,16>,2> arcs{};
    for(int u=0;u<16;u++)for(int b=0;b<2;b++){
        int x=(b<<4)|u;
        arcs[T[x]][u]|=1<<(x>>1);
    }
    array<vector<int>,2> go{vector<int>(65536),vector<int>(65536)};
    vector<vector<int>> pred(65536);
    for(int a=0;a<2;a++)for(int s=0;s<65536;s++){
        if(s)go[a][s]=go[a][s&(s-1)]|arcs[a][__builtin_ctz(unsigned(s))];
        pred[go[a][s]].push_back(s);
    }
    vector<unsigned char> bad(65536);
    vector<int> q{0};bad[0]=1;
    for(size_t j=0;j<q.size();j++)for(int s:pred[q[j]])if(!bad[s]){
        bad[s]=1;q.push_back(s);
    }
    Words W;
    for(int u=0;u<16;u++)for(int d=0;d<=4;d++)for(int w=0;w<(1<<d);w++){
        int s=1<<u;for(int j=0;j<d;j++)s=go[w>>j&1][s];
        if(!bad[s])W[u].emplace_back(w,d);
    }
    return W;
}
int boundary(const Table& T,const Words& W,int h,int steps){
    vector<int> val(1<<h),next(val.size()),out(1<<(h+4));
    for(int w=0;w<(1<<(h+4));w++)out[w]=core(T,w,h+4);
    for(int t=0;t<steps;t++){
        for(int prefix=0;prefix<(1<<h);prefix++){
            int worst=0;
            for(int a=0;a<16;a++){
                int w=(prefix<<4)|a, best=10000;
                for(auto [u,d]:W[prefix>>(h-4)]){
                    int v=(u<<(h-d))|(out[w]>>d);
                    best=min(best,d+val[v]);
                }
                worst=max(worst,best);
            }
            next[prefix]=worst;
        }
        val.swap(next);
    }
    return *max_element(val.begin(),val.end());
}
// Exact images for A/C in shift-normalized coordinates: J_c D, J_c^2=id.
bool primitive(int c,int n,int w,int max_steps){
    vector<uint8_t> A(1<<n);A[w]=1;
    for(int it=0;it<max_steps;it++){
        if(A.size()==1)return A[0];
        vector<uint8_t> der(1<<(n-1));
        for(int x=0;x<int(A.size());x++)if(A[x])
            der[(x^(x>>1))&mask(n-1)]=1;
        int N=n+2;
        assert(N<=26);
        vector<uint8_t> B(1<<N);
        bool full=true;
        for(int y=0;y<int(B.size());y++){
            int v=0;for(int i=N-4;i>=0;i--)v=2*v+R((y>>i)&15,c);
            B[y]=der[v];full=full&&B[y];
        }
        if(full)return true;
        for(;;){
            int m=B.size()/2;bool equalH=true,equalL=true;
            for(int z=0;z<m;z++){
                equalH=equalH&&(B[z]==B[z+m]);
                equalL=equalL&&(B[2*z]==B[2*z+1]);
            }
            if(equalH){B.resize(m);--N;}
            else if(equalL){for(int z=0;z<m;z++)B[z]=B[2*z];B.resize(m);--N;}
            else break;
            if(!N)break;
        }
        n=N;A.swap(B);
    }
    return false;
}
void finite_base(const Table& T,const Words& WL,const Words& reflected,
                 int init,int target,int sweeps){
    const int cap=17;
    Words WR;
    for(int s=0;s<16;s++)for(auto [v,d]:reflected[reversebits(s,4)])
        WR[s].emplace_back(reversebits(v,d),d);
    vector<vector<uint8_t>> good(cap+1);
    vector<vector<int>> out(cap+1);
    for(int n=0;n<=cap;n++){
        good[n].resize(1<<n,n<=init);
        if(n>=4){
            out[n].resize(1<<n);
            for(int w=0;w<(1<<n);w++)out[n][w]=core(T,w,n);
        }
    }
    for(int t=0;t<sweeps;t++)for(int n=4;n<=cap;n++){
        int k=n-4;
        for(int w=0;w<(1<<n);w++)if(!good[n][w]){
            const auto& left=WL[w>>k];const auto& right=WR[w&15];
            for(auto [u,d]:left){
                for(auto [v,e]:right){
                    int m=k+d+e;
                    if(m<=cap && good[m][(((u<<k)|out[n][w])<<e)|v]){
                        good[n][w]=1;break;
                    }
                }
                if(good[n][w])break;
            }
        }
    }
    for(int n=0;n<=target;n++)
        assert(all_of(good[n].begin(),good[n].end(),[](int x){return x!=0;}));
}
int main(){
    Table A=getF(0),C=getF(1),B{};
    for(int x=0;x<32;x++){
        int a=x>>4&1,b=x>>3&1,c=x>>2&1,d=x>>1&1,e=x&1;
        assert(A[x]==(b^c^((a^b)&((c&d)^((c^d^1)&e)))));
        assert(C[x]==(b^((a^b)&((c&d)^(c&e)^c^(d&e)))^(c&(d^e))^(d&e)));
        B[x]=ruleB(x);
        assert(B[x]==(R(x>>1,0)^R(x&15,0)));
    }
    vector<uint32_t> orbit;
    for(Table T:{A,B,C}){
        uint32_t mn=UINT32_MAX;
        for(int r=0;r<2;r++)for(int c=0;c<2;c++)for(int e=0;e<2;e++){
            uint32_t v=0;
            for(int w=0;w<32;w++)
                v|=uint32_t(T[(r?reversebits(w,5):w)^(c?31:0)]^e)<<w;
            mn=min(mn,v);
        }
        orbit.push_back(mn);
    }
    assert(orbit[0]==0x0fb24df0 && orbit[1]==0x0fb43f84 && orbit[2]==0x17f00fe8);
    for(int c=0;c<2;c++){
        Table T=c?C:A,TR=reflect(T);
        Words WL=witnesses(T),WR=witnesses(TR);
        int h=c?10:8,steps=c?80:34;
        int left=boundary(T,WL,h,steps),right=boundary(TR,WR,h,steps);
        assert(left==(c?100:46)&&right==(c?219:89)&&left+right<4*steps);
        int init=c?6:3, t=c?10:6;
        for(int n=1;n<=init;n++)for(int x=0;x<(1<<n);x++)
            assert(primitive(c,n,x,t));
        finite_base(T,WL,WR,init,h+3,c?17:6);
        cout<<(c?"C":"A")<<": left "<<left<<", right "<<right
            <<"; exact base completed through length "<<h+3<<"\n";
    }
    cout<<"B is conjugate to A; all three verified.\n";
}
```

The current replay additionally checks each of the 32 printed A and C formula values directly against the derivative factorizations. A follow-up search using the exact arXiv identifier, all-three question, Patt marker, and public settlement catalogue terms returned the source and mirrors, not a resolution.
