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
