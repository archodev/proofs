#!/usr/bin/env python3
"""Exact mirror-tree replay independent of the extremal recurrence."""
from sys import argv
depth=int(argv[1]) if len(argv)>1 else 8
def conv(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
def quotient(a,b):
    a=a.copy(); c=[0]*(len(a)-len(b)+1)
    for k in range(len(c)-1,-1,-1):
        c[k],r=divmod(a[k+len(b)-1],b[-1])
        assert r==0
        for i,u in enumerate(b):a[k+i]-=c[k]*u
    assert not any(a)
    return tuple(c)
def exchange(retained,old_max,mutated,sign):
    N=conv(old_max,old_max[::-1])
    shift=len(old_max)-len(retained)+sign
    for i,c in enumerate(conv(retained,retained[::-1])):N[shift+i]+=c
    return quotient(N,mutated[::-1])
def plus(u,v):return tuple(a+b for a,b in zip(u,v))
def val3(h):
    assert h>0
    n=0
    while h%3==0:h//=3;n+=1
    return n
def check(poly,w):
    assert (len(poly),val3(poly[0]*poly[-1])+1)==w,(poly,w)
seen=set();maxdeg=0
def main(U,V,W,u,v,w,sd,d):
    global maxdeg
    check(w,W);assert W not in seen
    seen.add(W);maxdeg=max(maxdeg,len(w)-1)
    if d:
        main(U,W,plus(U,W),u,w,exchange(u,w,v,sd),sd,d-1)
        main(V,W,plus(V,W),v,w,exchange(v,w,u,-sd),-sd,d-1)
main((1,0),(2,1),(3,1),(1,),(1,1),(1,2,2),1,depth)
print(len(seen),'exact mirror nodes; maximum degree',maxdeg)
