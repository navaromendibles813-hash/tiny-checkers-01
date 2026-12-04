import json as q,os,sys
from urllib.request import urlopen as u,Request as R
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def P(p,b):
 t=R(E+p,data=q.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u(t) as r:return q.load(r)
 except Exception as e:sys.exit(str(e))
D=((-1,-1),(-1,1),(1,-1),(1,1))
def C(i):return i//4,(i%4)*2+(i//4)%2
def I(r,c):return r*4+(c//2 if r%2==0 else (c-1)//2) if 0<=r<8 and 0<=c<8 and (r+c)%2==0 else -1
J=[]
for i in range(32):
 r,c=C(i);L=[]
 for a,b in D:
  m=I(r+a,c+b);l=I(r+2*a,c+2*b)
  if m>=0:L.append((m,l,a))
 J.append(L)
S=[]
for i in range(32):
 r,c=C(i);S.append(r*5+(6 if c in(3,4) else 0)+(10 if r==0 else 0)-(4 if c in(0,7) else 0))
K=[]
for i in range(32):
 r,c=C(i);K.append(8 if 2<=r<=5 and 2<=c<=5 else 0)
def G(b,i,p):
 o=[]
 def f(c,h,t):
  a=0
  for m,l,d in J[c]:
   if l<0:continue
   if p==1 and d<0:continue
   if p==-1 and d>0:continue
   x=b[m]
   if x and (x>0)!=(p>0) and b[l]==0 and m not in t:
    a=1;b[m]=0;b[c]=0;b[l]=p;t.add(m)
    if p==1 and l//4==7:o.append(h+[l])
    elif p==-1 and l//4==0:o.append(h+[l])
    else:f(l,h+[l],t)
    t.discard(m);b[m]=x;b[c]=p;b[l]=0
  if not a and len(h)>1:o.append(h)
 f(i,[i],set());return o
def H(b,i,p):
 for m,l,d in J[i]:
  if l<0:continue
  if p==1 and d<0:continue
  if p==-1 and d>0:continue
  x=b[m]
  if x and (x>0)!=(p>0) and b[l]==0:return 1
 return 0
def M(b,s):
 c=[]
 for i in range(32):
  p=b[i]
  if p and (p>0)==(s>0) and H(b,i,p):c+=G(b,i,p)
 if c:return c
 z=[]
 for i in range(32):
  p=b[i]
  if p and (p>0)==(s>0):
   for m,l,d in J[i]:
    if p==1 and d<0:continue
    if p==-1 and d>0:continue
    if b[m]==0:z.append([i,m])
 return z
def A(b,h):
 n=b[:];p=n[h[0]];n[h[0]]=0;k=0
 for x in range(1,len(h)):
  a,c=h[x-1],h[x];ra,ca=C(a);rb,cb=C(c)
  if abs(rb-ra)==2:n[I((ra+rb)//2,(ca+cb)//2)]=0;k+=1
 e=h[-1]
 if p==1 and e//4==7:p=2
 elif p==-1 and e//4==0:p=-2
 n[e]=p;return n,k
def V(b,s):
 t=0;u=275+(25 if sum(1 for x in b if x)<=6 else 0)
 for i in range(32):
  p=b[i]
  if not p:continue
  if p==1:v=100+S[i]
  elif p==-1:v=100+S[31-i]
  elif p==2:v=u+K[i]
  else:v=u+K[31-i]
  t+=v if p>0 else -v
 return t*s
N=[0];T={}
def Z(b,s,d,a,y):
 N[0]+=1
 if N[0]>20000:raise X()
 k=(tuple(b),s,d);e=T.get(k)
 if e is not None:return e
 v=M(b,s)
 if not v:return -100000-d
 if d==0:
  if any(abs(m[1]//4-m[0]//4)==2 for m in v):return Q(b,s,a,y)
  return V(b,s)
 v.sort(key=lambda m:(0 if abs(m[1]//4-m[0]//4)==2 else 1,-len(m)))
 w=-10**9;f=0
 for m in v:
  n,_=A(b,m)
  t=-Z(n,-s,d-1,-y,-a)
  if t>w:w=t
  if w>a:a=w
  if a>=y:f=1;break
 if not f:T[k]=w
 return w
def Q(b,s,a,y):
 N[0]+=1
 if N[0]>20000:raise X()
 v=M(b,s)
 if not v:return -100000
 t=V(b,s)
 if t>=y:return y
 if t>a:a=t
 c=[m for m in v if abs(m[1]//4-m[0]//4)==2]
 c.sort(key=lambda m:-len(m))
 for m in c:
  n,_=A(b,m)
  t=-Q(n,-s,-y,-a)
  if t>a:a=t
  if a>=y:break
 return a
class X(Exception):pass
def B(b,s):
 N[0]=0;T.clear()
 v=M(b,s)
 if not v:return
 v.sort(key=lambda m:(0 if abs(m[1]//4-m[0]//4)==2 else 1,-len(m)))
 z=v[0];d=1
 while d<=16:
  w=None;u=-10**9;a=-10**9
  try:
   for m in v:
    n,_=A(b,m)
    t=-Z(n,-s,d-1,-10**9,-a)
    if t>u:u,w=t,m
    if t>a:a=t
  except X:break
  if w is not None:
   z=w;v.remove(z);v.insert(0,z)
  if N[0]>=20000:break
  d+=1
 return z
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();o=t[0];s=1 if t[1]=="b" else -1
  b=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in o]
  m=B(b,s)
  mv="".join(chr(97+C(x)[1])+str(C(x)[0]+1) for x in m)
  g=P("/move",{"game":g["game"],"move":mv})
