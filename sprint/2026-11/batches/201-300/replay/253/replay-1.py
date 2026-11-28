bits = "0111111011011011"
V = lambda i,j:(i%4,j%4)
deg = {V(i,j):4 for i in range(4) for j in range(4)}
wt = {v:0 for v in deg}
for j in range(4):
 for i in range(4):
  s=i+4*j
  a,b,c,d=V(i,j),V(i+1,j),V(i+1,j+1),V(i,j+1)
  e=(a,c) if bits[s]=="1" else (b,d)
  for v in e:deg[v]+=1
  faces=((a,b,c),(a,c,d),(a,b,d),(b,c,d))
  for k,face in enumerate(faces):
   if 4*s+k in (9,21,33,61):
    assert (k<2)==(bits[s]=="1")
    for v,w in zip(face,(3,3,2)):wt[v]+=w
assert all(deg[v]+wt[v]==8 for v in deg)
