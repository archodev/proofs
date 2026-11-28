function selected(lines,omit=[]) {
const n=lines.length, names=[],I=new Map();
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){I.set(i*n+j,names.length);names.push([i,j])}
const id=(i,j)=>I.get(Math.min(i,j)*n+Math.max(i,j));
let M=Array.from({length:names.length},()=>[]),un=new Set(omit);
let order=[], hit=new Map();
for(let i=0;i<n;i++){
 let arr=[];
 for(let j=0;j<n;j++)if(i!==j){
   let q=lines[i][0]-lines[j][0],p=lines[j][1]-lines[i][1];if(q<0){p=-p;q=-q}if(q===0)return null;
   arr.push([p,q,id(i,j),j]);
 }
 arr.sort((a,b)=>a[0]*b[1]-b[0]*a[1]);if(arr.some((a,k)=>k&&a[0]*arr[k-1][1]===a[1]*arr[k-1][0]))return null;
 let a=-1;
 for(let [, ,j] of arr){
   if(un.has(j)) {if(a>=0){if(hit.has(j))return null;hit.set(j,i)}continue}
   if(a>=0){M[a].push(j);M[j].push(a);a=-1}else a=j;
 }
 if(a>=0)return null;
 order.push(arr.map(a=>a[3]));
}
let S=new Set(names.keys());for(let i of un)S.delete(i);
let cycles=[];while(S.size){
   let u=S.values().next().value,prev=-1,cyc=[];
   do {if(M[u].length!==2)return null;S.delete(u);cyc.push(u);let a=M[u].find(z=>z!==prev);prev=u;u=a} while(S.has(u));
   cycles.push(cyc);
}
return {cycles,order,hit:[...hit],names};
}
const a=selected([-74,-53,73,-107,-35,-84,119].map((b,i)=>[i,b]),[0,3,8]);
const b=selected([73571,76892,89713,82242,70570,53203,98578,7479,25968,24395,54938].map((b,i)=>[i,b]));
if(a?.cycles.length!==1||a.cycles[0].length!==18||a.hit.length!==0)throw Error("seven");
if(b?.cycles.length!==1||b.cycles[0].length!==55)throw Error("eleven");
console.log(a.cycles,b.cycles);

const companion=[
  {
    "n": 9,
    "b": [
      -4700,
      -2994,
      -2332,
      -3387,
      2550,
      -4139,
      1800,
      2761,
      2782
    ],
    "omits": [
      10,
      12,
      27
    ],
    "hits": [
      [
        27,
        4
      ],
      [
        12,
        6
      ]
    ],
    "cycle": 33,
    "pairs": [
      [
        1,
        4
      ],
      [
        1,
        6
      ],
      [
        4,
        6
      ]
    ]
  },
  {
    "n": 10,
    "b": [
      -262,
      -3548,
      4232,
      -2767,
      231,
      -3511,
      246,
      -2851,
      -565,
      -958
    ],
    "omits": [
      0,
      20,
      25,
      33,
      43
    ],
    "hits": [
      [
        25,
        5
      ],
      [
        20,
        6
      ],
      [
        43,
        7
      ],
      [
        33,
        8
      ]
    ],
    "cycle": 40,
    "pairs": [
      [
        0,
        1
      ],
      [
        2,
        6
      ],
      [
        3,
        5
      ],
      [
        4,
        8
      ],
      [
        7,
        9
      ]
    ]
  },
  {
    "n": 12,
    "b": [
      148,
      703,
      1835,
      -1246,
      1991,
      -3513,
      -2425,
      188,
      3915,
      4559,
      -881,
      -1165
    ],
    "omits": [
      4,
      11,
      30,
      52,
      59,
      63
    ],
    "hits": [
      [
        52,
        8
      ],
      [
        59,
        11
      ]
    ],
    "cycle": 60,
    "pairs": [
      [
        0,
        5
      ],
      [
        1,
        2
      ],
      [
        3,
        4
      ],
      [
        6,
        8
      ],
      [
        7,
        11
      ],
      [
        9,
        10
      ]
    ]
  },
  {
    "n": 14,
    "b": [
      906,
      -2534,
      2674,
      1730,
      -719,
      2908,
      -3457,
      -2853,
      2960,
      -2980,
      -1557,
      -4995,
      -653,
      -1882
    ],
    "omits": [
      2,
      13,
      47,
      62,
      70,
      81,
      88
    ],
    "hits": [
      [
        62,
        5
      ],
      [
        47,
        6
      ]
    ],
    "cycle": 84,
    "pairs": [
      [
        0,
        3
      ],
      [
        1,
        2
      ],
      [
        4,
        6
      ],
      [
        5,
        13
      ],
      [
        7,
        8
      ],
      [
        9,
        10
      ],
      [
        11,
        12
      ]
    ]
  }
];
for(const {n,b,omits,cycle} of companion) {
  const z=selected(b.map((v,i)=>[i,v]),omits);
  if(z?.cycles.length!==1||z.cycles[0].length!==cycle)throw Error(n);
}
