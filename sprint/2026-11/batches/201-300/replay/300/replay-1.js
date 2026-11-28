function skeletonsOne(){
 const ans=[];
 for(let b=2;b<=9;b++)for(let T=0;T<1<<b;T++){
   let left=[],right=[],flex=[],x=0;
   for(let i=0;i<b;i++){
     left[i]=x++;if(T>>i&1){right[i]=x++;flex.push(i);}else right[i]=left[i];
   }
   let t=flex.length;
   if(b+t<3||b*(b-1)/2>4*b-3*t)continue;
   let red=left.map((_,i)=>[right[i],left[(i+1)%b]]);
   const key=(x,y)=>Math.min(x,y)*16+Math.max(x,y);
   const redSet=new Set(red.map(([x,y])=>key(x,y))), inc=Array(x).fill(0);
   for(let i=0;i<b;i++)for(let v of red[i])inc[v]|=1<<i;
   let got=0,hits=0,ord=[0],inb=[],outb=[];
   function check(o){
     let blue=[], cf=Array(b).fill(0);
     for(let i=0;i<b;i++){
       let l=outb[ord[i]],r=inb[ord[(i+1)%b]];
       if(redSet.has(key(l,r)))return;
       blue.push([l,r]);
       for(let j=0;j<b;j++)if(inc[l]>>j&1)cf[j]|=inc[r];else if(inc[r]>>j&1)cf[j]|=inc[l];
     }
     if(cf.some((v,i)=>v!==(((1<<b)-1)^(1<<i))))return;
     hits++;
     let re=red.map(([i,j])=>(1<<i)|(1<<j)), bl=blue.map(([i,j])=>(1<<i)|(1<<j));
     for(let S=0;S<1<<x;S++){
       let d=0;for(let m of re)if((S&m)===m)d++;
       if(d<2)continue;
       for(let m of bl)if((S&m)===m)d--;
       if(d>1)return;
     }
     got++;
     ans.push({b,t,T,ord:ord.slice(),o});
   }
   function perm(U){
     if(ord.length===b){
       for(let o=0;o<1<<t;o++){
         for(let i=0;i<b;i++){let j=flex.indexOf(i),sw=j>=0&&(o>>j&1);
           inb[i]=sw?right[i]:left[i];outb[i]=sw?left[i]:right[i];}
         check(o);
       } return;
     }
     for(let i=1;i<b;i++)if(!(U>>i&1)){ord.push(i);perm(U|1<<i);ord.pop()}
   }
   perm(1);
 }
 return ans;
}

function countsOne(N,linear,S){
 let ans=0n,forms={};
 if(N<=2)return {ans:1n,forms:{},baseline:1n};
 const gcd=(x,y)=>{while(y)[x,y]=[y,x%y];return x};
 let baseline=0n;
 if(linear) baseline=N===3?1n:0n;
 else for(let j=0;j<N;j++)if(gcd(j,N)===1)baseline++;
 // Aggregate integer numerators by number b of marked missing base gaps.
 const occ=new Map();
 const mod=(x)=>x<0?x+N:x>=N?x-N:x;
 for(const {b,t,T,ord,o} of S){
   let lengths=[],flex=[];for(let i=0;i<b;i++){if(T>>i&1){lengths.push(2);flex.push(i);}else lengths.push(1);}
   if(N<b+t||!t&&N!==b)continue;
   let got=0n;
   function count(){
     let start=[],x=0;for(let L of lengths){start.push(x);x+=L}
     let q=[];for(let i of ord){const k=flex.indexOf(i),rev=k>=0&&(o>>k&1);for(let j=0;j<lengths[i];j++)q.push(start[i]+(rev?lengths[i]-1-j:j))}
     for(let s=0;s<N;s++){
       let cur=linear?1:0,begin=cur,c=0;
       do{cur=mod(q[mod(cur+s)]-(linear?q[s]:0));c++;}while(cur!==begin&&c<N);
       if(c===N-(linear?1:0))got++;
     }
   }
   function fill(k,left){
     if(k===t){if(!left)count();return}
     const v=flex[k];
     if(k+1===t){lengths[v]=2+left;count();return}
     for(let z=0;z<=left;z++){lengths[v]=2+z;fill(k+1,left-z);}
   }
   fill(0,N-b-t);
   occ.set(b,(occ.get(b)||0n)+got);
   let key=[b,t];forms[key]=(forms[key]||0n)+got;
 }
 for(let [b,z] of occ){let v=BigInt(linear?1:N)*z;if(v%BigInt(b))throw Error([N,b,z]);ans+=v/BigInt(b);}
 return {ans:ans+baseline,forms,baseline};
}

const S=skeletonsOne(), support={};
for(const {b,t} of S)support[[b,t]]=(support[[b,t]]||0)+1;
const expected={"2,2":2,"3,2":6,"3,3":8,"4,2":8,"4,3":16,"5,0":2,
 "5,1":10,"5,2":30,"5,3":20,"7,0":2};
if(S.length!==104||Object.keys(expected).length!==Object.keys(support).length
 ||Object.entries(expected).some(([k,n])=>support[k]!==n))throw Error("skeletons");
const lin=[1,1,2,6,16,35,60,80,118,146];
const cyc=[1,1,2,6,24,84,244,516,960,1664];
for(let n=2;n<=10;n++){
 if(countsOne(n+1,true,S).ans!==BigInt(lin[n-1]))throw Error(["lin",n]);
 if(countsOne(n,false,S).ans!==BigInt(cyc[n-1]))throw Error(["cyc",n]);
}
console.log(support,lin,cyc);

// Independent direct replay, using actual subsets of [n] rather than defect skeletons.
function bruteHole(n,cyc){
 const tot=1<<n, D=new Uint8Array(tot), im=new Uint16Array(tot),
   bit=new Uint8Array(tot);
 for(let s=1;s<tot;s++){
   const a=s&-s;bit[a]=31-Math.clz32(a);
   for(let i=0;i<n;i++)if((s>>i&1)&&((!cyc&&i===n-1)||!(s>>((i+1)%n)&1)))D[s]++;
 }
 let p=[],a=0,b=0;
 function rec(h) {
   if(p.length===n){
     let pass=true;
     for(let s=1;s<tot;s++){
       const m=s&-s;im[s]=im[s-m]|1<<p[bit[m]];
       if(D[im[s]]-D[s]>1){pass=false;break}
     }
     if(!pass)return;a++;
     let c=0,v=0;do{v=p[v];c++}while(v!==0);
     if(c===n)b++;return;
   }
   for(let x=0;x<n;x++)if(!(h>>x&1)){p.push(x);rec(h|1<<x);p.pop()}
 }
 rec(0);return [a,b];
}
const linAll=[1,2,6,24,84,242,522,962,1592];
const cycAll=[1,2,6,24,120,504,1694,4176,8658];
for(let n=1;n<=9;n++)for(let cyclic of [false,true]){
 const [a,b]=bruteHole(n,cyclic);
 if(a!==(cyclic?cycAll:linAll)[n-1]||b!==(cyclic?cyc:lin)[n-1])
   throw Error(["subset replay",n,cyclic]);
}
