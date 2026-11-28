from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, factorial,prod

def choices(m):
    # Each entry gives how many copies have appeared (0, 1, or 2).
    top = max((j for j,t in enumerate(m) if t == 1), default=-1)
    carry=0
    for j,t in enumerate(m):
        if (t==0 and j>top) or j==top:
            nxt=list(m)
            nxt[j]+=1
            yield tuple(nxt), carry+t==0
        carry=max(0,carry+t-1)

def exact(n,lucky):
    # Lucky indices are 1-based. Reject any out-of-range index.
    lucky=frozenset(lucky)
    if not lucky <= set(range(1,2*n+1)):return 0
    @lru_cache(None)
    def step(m):
        j=sum(m)+1
        if j==2*n+1:return 1
        return sum(step(w) for w,flag in choices(m) if flag == (j in lucky))
    return step((0,)*n)

def all_by_dp(n):
    # The unexpanded recurrence is compact; this routine expands it
    # for small n to compare every coefficient with direct generation.
    prev={(0,)*n:Counter({0:1})}
    for j in range(2*n):
        nxt={}
        for m,counts in prev.items():
            for w,flag in choices(m):
                out=nxt.setdefault(w,Counter())
                bit=(1<<j) if flag else 0
                for mask,count in counts.items():
                    out[mask|bit]+=count
        prev=nxt
    return prev[(2,)*n]

def direct(n):
    def words(n):
        if n==0:
            yield (); return
        for w in words(n-1):
            for g in range(len(w)+1):
                yield w[:g]+(n,n)+w[g:]
    out=Counter()
    for w in words(n):
        occupied=set(); mask=0
        for i,x in enumerate(w):
            y=x
            while y in occupied:y+=1
            assert y<=2*n
            occupied.add(y)
            if x==y: mask|=1<<i
        out[mask]+=1
    return out


def fast(n,I):
  I=frozenset(I)
  if any(i<1 or i>2*n for i in I):return 0
  p=[3**i for i in range(n)]
  layer={0:1}
  for car in range(1,2*n+1):
    new={}
    expected=(car in I)
    for code,number in layer.items():
      st=code
      digits=[]
      top=-1
      for j in range(n):
        st,d=divmod(st,3)
        digits.append(d)
        if d==1:top=j
      carry=0
      for j,d in enumerate(digits):
        if (j==top or (d==0 and j>top)) and (carry+d==0)==expected:
          nxt=code+p[j]
          new[nxt]=new.get(nxt,0)+number
        carry=max(0,carry+d-1)
    layer=new
    if not layer:return 0
  return layer.get(3**n-1,0)

def profile_by_insertion(n):
  current=Counter({"":1})
  for k in range(n):
    new=Counter()
    for code,number in current.items():
      for p in range(len(code)+1):
        z=code[:p]+"OO"+code[p:]
        first=z.index("O")
        z=z[:first]+("L" if first==p else "U")+z[first+1:]
        new[z]+=number
    current=new
  by_lucky=Counter()
  for z,c in current.items():
    m=sum(1<<i for i,v in enumerate(z) if v=="L")
    by_lucky[m]+=c
  return by_lucky

if __name__=="__main__":
    for n in range(8):
        d=direct(n)
        c=all_by_dp(n)
        assert d==c==profile_by_insertion(n),(n,d,c)
        assert sum(d.values())==prod(range(1,2*n,2))
        if n:
            assert d[1]==factorial(n-1)
            assert sum(z for m,z in d.items() if m.bit_count()==n)==comb(2*n,n)//(n+1)
            assert all(fast(n,[i+1 for i in range(2*n) if m>>i&1])==z for m,z in d.items())
        print(n,len(d),sum(d.values()),flush=True)
    assert fast(4,{1,4,8})==0
    print("Examples:",fast(4,{1,3,6}),fast(4,{1,4,8}),fast(7,{1,2,5,8}),flush=True)
