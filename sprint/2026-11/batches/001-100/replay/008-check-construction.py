faces={(0,1,2)}
adj=[set() for i in range(19)]
def edge(x,y):
    adj[x].add(y); adj[y].add(x)
edge(0,1); edge(1,2); edge(2,0)
hist=[[0,1,2],[1,2,3],[0,1,3],[2,3,4],[0,1,5],[1,5,7],[1,3,5],[5,7,8],[3,5,9],[3,0,5],[0,1,7],[2,0,3],[7,0,13],[5,0,7],[1,7,13],[7,13,17]]
for i,f in enumerate(hist,3):
    f=tuple(sorted(f))
    assert f in faces
    faces.remove(f)
    for v in f: edge(i,v)
    for j in range(3):
        faces.add(tuple(sorted((i,f[j],f[(j+1)%3]))))
assert sum(map(len,adj))==102
# Number of additional vertices on longest induced path from u;
# ban is a set of vertices forbidden for subsequent steps.
def radius(u,ban):
    return max((1+radius(v,ban|adj[u]|{u}) for v in adj[u]-ban),default=0)
assert max(radius(u,{u}) for u in range(19))<5
assert (radius(0,{0,1}),radius(1,{0,1}),
        radius(0,{0,1}|adj[1]),radius(1,{0,1}|adj[0]))==(2,2,1,2)
