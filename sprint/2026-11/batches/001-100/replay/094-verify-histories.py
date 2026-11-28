from itertools import permutations,combinations
from collections import deque
import sys

def avoid(seq,indices):
 return not any(seq[i]>seq[l]>seq[j]>seq[k] for i,j,k,l in indices)

def canonical(pi):
 pos={v:i for i,v in enumerate(pi)}
 c=[]; records=[]; last=0
 for x in pi:
  if x>last:
   for z in range(last+1,x):
    d=sum(pos[y]<pos[z] for y in c)
    c.insert(d,z); records.append(('L',d))
   records.extend((('L',0),('O',None))) # expanded bypass
   last=x
  else:
   assert c.pop(0)==x
   records.append(('O',None))
 assert not c
 return records

def forward(trace):
 b=deque(); rev=[]
 for op,d in trace:
  if op=='O':
   assert b
   if b[0]==1:
    b.popleft();rev.append('st')
   else:
    b[0]-=1;rev.append('s')
  elif not b:
   assert d==0
   b.appendleft(1);rev.append('p')
  else:
   r=b.popleft()
   assert 0<=d<=r
   if d==r:
    b.appendleft(r+1);rev.append('pt')
   else:
    b.appendleft(r-d);b.appendleft(d+1);rev.append('p')
 assert not b
 return ''.join(reversed(rev))

def tokenize(w):
 i=0
 while i<len(w):
  assert w[i] in 'sp'
  j=i+1+(i+1<len(w) and w[i+1]=='t')
  yield w[i:j];i=j

def inverse(w):
 b=deque(); rev=[]
 for g in tokenize(w):
  if g=='st':
   b.appendleft(1); rev.append(('O',None))
  elif g=='s':
   assert b
   b[0]+=1;rev.append(('O',None))
  elif g=='pt':
   assert b and b[0]>=2
   b[0]-=1;rev.append(('L',b[0]))
  else:
   assert g=='p' and b
   r=b.popleft()
   if b:
    b[0]+=r-1
   else:assert r==1
   rev.append(('L',r-1))
 assert not b
 return list(reversed(rev))

def run(trace):
 c=[]; out=[]; j=0
 for op,d in trace:
  if op=='L':
   assert 0<=d<=len(c)
   assert all(c[i]<c[i+1] for i in range(d-1))
   j+=1;c.insert(d,j)
  else:out.append(c.pop(0))
 assert not c
 return tuple(out)

def input_of(w):
 A=[]; B=[]; out=[]; k=0
 for x in w:
  if x=='s':k+=1;A.append(k)
  elif x=='t':B.append(A.pop())
  else:out.append(B.pop())
 assert not A and not B
 code={a:j for j,a in enumerate(out,1)}
 return tuple(code[i] for i in range(1,k+1))

def greed(p):
 A=[]; B=[]; w=[]; i=0; j=1
 while j<=len(p):
  if B and B[-1]==j:
   B.pop();j+=1;w.append('p')
  elif A and (not B or A[-1]<B[-1]):
   B.append(A.pop());w.append('t')
  elif i<len(p) and (not A or p[i]<A[-1]):
   A.append(p[i]);i+=1;w.append('s')
  else:return None
 assert not A and not B and i==len(p)
 return ''.join(w)

def greedy_words(n):
 pref=['']; path=[(0,0)]
 def dfs(s,t,p):
  a,b=path[-1]; last=pref[-1]
  if p==n:
   yield ''.join(pref);return
  if s<n:
   pref.append('s');path.append((a+1,b))
   yield from dfs(s+1,t,p)
   path.pop();pref.pop()
  if p<t and last!='s':
   pref.append('p');path.append((a,b-1))
   yield from dfs(s,t,p+1)
   path.pop();pref.pop()
  if t<s and last!='t':
   for a0,b0 in reversed(path[:-1]):
    if a0<a or b0<b:break
    if a0==a and b0==b:return
   pref.append('t');path.append((a-1,b+1))
   yield from dfs(s,t+1,p)
   path.pop();pref.pop()
 yield from dfs(0,0,0)

if __name__=='__main__':
 for n in range(int(sys.argv[1])+1):
  idx=list(combinations(range(n),4))
  mp={}
  stk={}
  for p in permutations(range(1,n+1)):
   if avoid(p,idx):
    trace=canonical(p);w=forward(trace)
    assert inverse(w)==trace and w not in mp
    mp[w]=p
   g=greed(p)
   if g is not None:
    assert g not in stk;stk[g]=p
  seen=set(greedy_words(n))
  assert seen==set(mp)==set(stk)
  assert all(input_of(w)==stk[w] and run(inverse(w))==mp[w] for w in seen)
  print(n,len(seen),flush=True)
 p=(3,1,5,2,4)
 a=canonical(p);w=forward(a)
 print('example',p,a,w,list(tokenize(w)),input_of(w))
