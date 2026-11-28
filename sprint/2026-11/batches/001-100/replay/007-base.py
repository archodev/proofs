#!/usr/bin/env python3
from collections import Counter, defaultdict
from itertools import combinations

# Tutte graph data, one row of upper-triangular adjacency per vertex.
ROWS='''1 2 3;4 26;10 11;18 19;5 33;6 29;7 27;8 14;9 38;10 37;39;12 39;13 35;14 15;34;16 22;17 44;18 43;45;20 45;21 41;22 23;40;24 27;25 32;26 31;33;28;29 32;30;31 33;32;;;35 38;36;37 39;38;;;41 44;42;43 45;44;;'''

def graph(edges,n):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v); adj[v].add(u)
    return adj

def bfs(adj,src,excluded=frozenset()):
    d={u:0 for u in src}
    todo=list(src)
    for u in todo:
        for v in adj[u]-excluded:
            if v not in d:
                d[v]=d[u]+1
                todo.append(v)
    return d

def tutti():
    out=[[int(v) for v in row.split()] for row in ROWS.split(';')]
    assert len(out)==46
    return graph(((u,v) for u,row in enumerate(out) for v in row),46)

def peripheral(adj):
    V=set(range(len(adj)))
    cycles=[]
    def visit(start,path):
        for v in adj[path[-1]]:
            if v<=start or v in path or any(v in adj[u] for u in path[1:-1]):
                continue
            if len(path)>1 and v in adj[start]:
                if path[1]<v:
                    cyc=tuple((*path,v))
                    outside=V-set(cyc)
                    if outside and len(bfs(adj,[min(outside)],set(cyc)))==len(outside):
                        cycles.append(cyc)
            else:
                visit(start,(*path,v))
    for v in V:
        visit(v,(v,))
    return sorted(cycles)

def dual_from_faces(Pfaces,n):
    edge2face=defaultdict(list)
    for i,C in enumerate(Pfaces):
        for u,v in zip(C,C[1:]+C[:1]):
            edge2face[tuple(sorted((u,v)))].append(i)
    assert len(edge2face)==69
    assert all(len(pair)==2 for pair in edge2face.values())
    assert len({tuple(sorted(a)) for a in edge2face.values()})==69
    adj=graph(edge2face.values(),len(Pfaces))
    triangles=tuple(tuple(i for i,C in enumerate(Pfaces) if v in C) for v in range(n))
    assert all(len(F)==3 for F in triangles)
    return adj,triangles

def star(T,facial):
    e={(u,v) for u,N in enumerate(T) for v in N if u<v}
    outer=[]
    for z,C in enumerate(facial,len(T)):
        e.update((v,z) for v in C)
        outer.extend((u,v,z) for u,v in combinations(C,2))
    return graph(e,len(T)+len(facial)),outer

def depth_hist(H,faces):
    return Counter(1+max(bfs(H,F).values()) for F in faces)

def stars_depth():
    P=tutti()
    assert all(len(N)==3 for N in P)
    assert all(len(bfs(P,[next(i for i in range(46) if i not in S)],set(S)))==46-len(S)
               for size in range(3) for S in combinations(range(46),size))
    faces=peripheral(P)
    assert len(faces)==25 # 69 - 46 + 2
    T,triangles=dual_from_faces(faces,len(P))
    H,outer=star(T,triangles)
    depths=depth_hist(H,outer)
    print('faces of Tutte graph:', Counter(map(len,faces)))
    print('starred dual depth distribution:', sorted(depths.items()))
    print('first face attaining 4:', next(F for F in outer if max(bfs(H,F).values())==3))
    assert min(depths)==4
    return triangles

if __name__=='__main__':
    stars_depth()

def sequence():
    # Set up the triangular faces of T_0, the dual of the Tutte graph.
    P=tutti()
    _,facial=dual_from_faces(peripheral(P),len(P))
    triangles=set(facial)
    active=facial[0]
    nT=25
    while True:
        tri=sorted(triangles)
        T=graph((e for C in tri for e in combinations(C,2)),nT)
        H,faces=star(T,tri)
        depth,opt=min((1+max(bfs(H,F).values()),F) for F in faces)
        yield depth,opt,H,faces
        triangles.remove(tuple(sorted(active)))
        triangles.update(tuple(sorted((u,v,nT))) for u,v in combinations(active,2))
        active=active[1],active[2],nT
        nT+=1

def exact_example(k):
    assert k>=4
    for i,(depth,opt,H,faces) in enumerate(sequence()):
        if depth==k:
            assert i<=6*(k-1)
            return i,opt,H,faces

if __name__=='__main__':
    from sys import argv
    if len(argv)>1:
        k=int(argv[1])
        i,F,H,_=exact_example(k)
        print('k, steps, vertices, edges, optimum outer triangle:',
              k,i,len(H),sum(map(len,H))//2,F)
