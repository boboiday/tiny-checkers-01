import os,http.client,json,random
S=[chr(97+2*(i%4)+((i//4)&1))+str(i//4+1)for i in range(32)]
D=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);l=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   q=x*4+y//2;u,v=r+2*a,f+2*b
   l.append((q,u*4+v//2 if 0<=u<8 and 0<=v<8 else -1))
 D.append(l)
M={}
for i in range(32):
 for a,b in D[i]:
  if b>=0:M[(i,b)]=a
R=random.Random(20261201)
Q=[[R.getrandbits(64)for _ in range(5)]for _ in range(32)]
N=0;T={};K=30000;W=100000
def C(b,i,p,o,t):
 s=(p-1)//2;k=p%2==0;r=i//4;f=0
 for a,u in D[i]:
  if u<0:continue
  q=b[a]
  if q and(q-1)//2!=s and b[u]==0 and(k or(s==0 and u//4>r)or(s==1 and u//4<r)):
   f=1;b[a]=0;b[i]=0;b[u]=p
   if not k and((s==0 and u>=28)or(s==1 and u<4)):o.append(tuple(t+[u]))
   else:C(b,u,p,o,t+[u])
   b[a]=q;b[i]=p;b[u]=0
 if not f and len(t)>1:o.append(tuple(t))
def P(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:C(b,i,p,o,[i])
 return o
def G(b,s):
 c=P(b,s)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   k=p%2==0;r=i//4
   for a,u in D[i]:
    if b[a]==0 and(k or(s==0 and a//4>r)or(s==1 and a//4<r)):m.append((i,a))
 return m
def A(b,m):
 o=b[m[0]];p=o;b[m[0]]=0;c=[]
 for a,u in zip(m,m[1:]):
  if abs(a//4-u//4)==2:
   d=M[(a,u)];c.append((d,b[d]));b[d]=0
 l=m[-1]
 if p==1 and l>=28:p=2
 elif p==3 and l<4:p=4
 b[l]=p
 return o,c
def U(b,m,o,c):
 b[m[-1]]=0
 for d,q in c:b[d]=q
 b[m[0]]=o
def F(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+6*(i//4)
  elif p==2:s+=300
  elif p==3:s-=100+6*(7-i//4)
  elif p==4:s-=300
 return s
def Z(b,s):
 h=Q[0][0] if s else 0
 for i,p in enumerate(b):
  if p:h^=Q[i][p]
 return h
class E(Exception):pass
def O(b,ms,s,t):
 def k(m):
  v=0
  if m==t:v+=100000
  if len(m)>2 or abs(m[0]//4-m[1]//4)==2:
   q=b[M[(m[0],m[1])]];v+=1000+(100 if q in(1,3)else 300)
  if(s==0 and m[-1]>=28)or(s==1 and m[-1]<4):v+=500
  return -v
 return sorted(ms,key=k)
def X(b,s,a,e,q,y):
 global N
 N+=1
 if N>K:raise E
 if q>=40:return 0
 t=F(b)if s==0 else-F(b)
 if t>=e:return e
 if t>a:a=t
 c=P(b,s)
 if not c:
  if not G(b,s):return-W+y
  return a
 for m in O(b,c,s,None):
  o,z=A(b,m)
  try:v=-X(b,1-s,-e,-a,0,y+1)
  finally:U(b,m,o,z)
  if v>=e:return e
  if v>a:a=v
 return a
def Sr(b,s,d,a,e,q,y):
 global N
 N+=1
 if N>K:raise E
 if q>=40:return 0
 if d<=0:return X(b,s,a,e,q,y)
 h=Z(b,s)^q;x=T.get(h);t=None
 if x and x[0]>=d:
  t=x[3]
  if x[1]==0:return x[2]
  if x[1]==1 and x[2]>=e:return x[2]
  if x[1]==2 and x[2]<=a:return x[2]
 ms=G(b,s)
 if not ms:return-W+y
 ms=O(b,ms,s,t);v=-W;g=ms[0];f=2
 for m in ms:
  w=len(m)>2 or abs(m[0]//4-m[1]//4)==2
  o,z=A(b,m)
  try:r=-Sr(b,1-s,d-1,-e,-a,0 if w else q+1,y+1)
  finally:U(b,m,o,z)
  if r>v:v=r;g=m
  if r>a:a=r;f=0
  if a>=e:f=1;break
 if len(T)>400000:T.clear()
 T[h]=(d,f,v,g)
 return v
def H(b,s,q):
 ms=G(b,s)
 if len(ms)==1:return ms[0],ms
 global N
 N=0;o=O(b,ms,s,None);w=ms[0];d=1
 try:
  while d<40:
   a=-W;cur=None;cv=-W
   for m in o:
    x=len(m)>2 or abs(m[0]//4-m[1]//4)==2
    z,c=A(b,m)
    try:v=-Sr(b,1-s,d-1,-W,-a,0 if x else q+1,1)
    finally:U(b,m,z,c)
    if v>cv:cv=v;cur=m
    if v>a:a=v
   w=cur;o=[w]+[m for m in o if m!=w];d+=1
 except E:pass
 return w,o
def J(p,d):
 c=http.client.HTTPConnection(Ho,Po)
 c.request('POST',p,json.dumps(d),{'Content-Type':'application/json'})
 r=c.getresponse();t=r.read();c.close()
 return r.status,json.loads(t)if t else{}
u=os.environ['MAKEFUN_ENV_URL'].split('://',1)[1].split('/',1)[0]
Ho,Po=(u.split(':')+['80'])[:2];Po=int(Po)
while 1:
 _,g=J('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  p=g['position'].split();b=[0]*32
  for i,ch in enumerate(p[0]):b[i]='.bBwW'.find(ch)
  s=0 if p[1]=='b'else 1;q=int(p[2]);n=g['game']
  mv,od=H(b,s,q)
  for m in [mv]+[x for x in od if x!=mv]:
   st,g=J('/move',{'game':n,'move':''.join(S[x]for x in m)})
   if st!=400:break
