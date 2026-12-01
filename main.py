import os,json,http.client
M=100000
T={};X=Exception
def h(x,s,m):return ((x&~m)<<s)&~(-1<<64) if s>0 else (x&~m)>>-s
def A(B,sd,m):
 B=list(B);p,c,k=m;u=1<<p[0];v=1<<p[-1];o=sd*2;e=2-o
 if B[o]&u:B[o]^=u;B[o+1 if k else o]|=v
 else:B[o+1]^=u|v
 B[e]&=~c;B[e+1]&=~c
 return tuple(B)
def J(B,sd,s,g,p,c,o,v):
 bm,bk,wm,wk=B;e=(wm|wk) if sd==0 else (bm|bk);a=bm|bk|wm|wk;l=7 if sd==0 else 0;z=0
 for d in(7,9,-7,-9):
  q=1 if d in(9,-7) else -1;f=s&7;r=s>>3
  if not g and (sd==0)!=(d>0):continue
  if 0<=f+2*q<8 and (r<6 if d>0 else r>1):
   m=s+d;n=s+2*d
   if e>>m&1 and not a>>n&1:
    w=(not g) and (n>>3)==l;u=300 if (B[3] if sd==0 else B[1])>>m&1 else 100
    if w:o.append((p+(n,),c|1<<m,1,v+u))
    else:J(A(B,sd,((s,n),1<<m,0)),sd,n,g,p+(n,),c|1<<m,o,v+u)
    z=1
 if not z and len(p)>1:o.append((p,c,0,v))
def G(B,sd,q):
 bm,bk,wm,wk=B;n=bm if sd==0 else wm;g=bk if sd==0 else wk;e=(wm|wk) if sd==0 else (bm|bk);a=~(bm|bk|wm|wk);l=7 if sd==0 else 0;C=[];P=[]
 for s in(7,9,-7,-9):
  mk=0x0101010101010101 if s in(7,-9) else 0x8080808080808080;w=(sd==0)==(s>0);z=(n|g) if w else g
  if not z:continue
  d=h(z,s,mk)&e;x=h(d,s,mk)&a
  while x:
   b=x&-x;t=b.bit_length()-1;o=t-2*s;u=(g>>o)&1;mid=1<<(t-s);val=300 if (B[3] if sd==0 else B[1])>>(t-s)&1 else 100
   if (t>>3)==l and not u:C.append(((o,t),mid,1,val))
   else:
    D=A(B,sd,((o,t),mid,0));J(D,sd,t,u,(o,t),mid,C,val)
   x^=b
  if not q:
   x=h(z,s,mk)&a
   while x:
    b=x&-x;t=b.bit_length()-1;o=t-s;u=(g>>o)&1;P.append(((o,t),0,(not u) and (t>>3)==l,0));x^=b
 return C if C else [] if q else P
def V(B,sd):
 bm,bk,wm,wk=B;e=300*(bk.bit_count()-wk.bit_count())
 for r in range(8):o=r*8;e+=(100+8*r)*((bm>>o)&255).bit_count()-(156-8*r)*((wm>>o)&255).bit_count()
 e+=e*(24-(bm|bk|wm|wk).bit_count())//32
 return e if sd==0 else -e
def O(ms,t):ms.sort(key=lambda m:-(m[3]*16+(400 if m[2] else 0)+(1e5 if t and m[0]==t else 0)))
def Q(B,sd,a,be,pl,q):
 global N;N+=1
 if N>L:raise X
 if q>=40:return 0
 v=V(B,sd)
 if v>=be:return v
 if v>a:a=v
 ms=G(B,sd,1)
 if not ms:return a if G(B,sd,0) else -M+pl
 O(ms,0)
 for m in ms:
  v=-Q(A(B,sd,m[:3]),1-sd,-be,-a,pl+1,0)
  if v>a:a=v
  if a>=be:break
 return a
def S(B,sd,d,a,be,pl,q):
 global N;N+=1
 if N>L:raise X
 if q>=40:return 0
 k=tuple(B)+(sd,);e=T.get(k);t=0
 if e and e[0]>=d and (e[1]==0 or e[1]==1 and e[2]>=be or e[1]==2 and e[2]<=a):return e[2]
 if e:t=e[3]
 if d<=0:return Q(B,sd,a,be,pl,q)
 ms=G(B,sd,0)
 if not ms:return -M+pl
 O(ms,t);b=-M;u=0;o=a
 for i,m in enumerate(ms):
  D=A(B,sd,m[:3]);n=0 if m[1] else q+1
  if i==0:v=-S(D,1-sd,d-1,-be,-a,pl+1,n)
  else:
   r=1 if i>=3 and d>=3 and not m[1] else 0
   v=-S(D,1-sd,d-1-r,-a-1,-a,pl+1,n)
   if v>a:v=-S(D,1-sd,d-1,-be,-a,pl+1,n)
  if v>b:b=v;u=m[0]
  if v>a:
   a=v
   if a>=be:break
 T[k]=(d,2 if b<=o else 1 if b>=be else 0,b,u)
 return b
def C(B,sd,q):
 global N,L;ms=G(B,sd,0)
 if not ms:return None,[]
 if len(ms)==1:return ms[0],ms
 O(ms,0);b=ms[0];N=0;L=16000;T.clear()
 for d in range(12):
  try:
   o=b;w=-M;z=[]
   for i,m in enumerate(ms):
    D=A(B,sd,m[:3]);n=0 if m[1] else q+1
    if i==0:v=-S(D,1-sd,d,-M,-w,1,n)
    else:
     v=-S(D,1-sd,d,-w-1,-w,1,n)
     if v>w:v=-S(D,1-sd,d,-M,-w,1,n)
    z.append((v,m))
    if v>w:w=v;o=m
   z.sort(reverse=1);ms=[m for _,m in z];b=o
  except X:break
 return b,ms
def main():
 ho,po=os.environ['MAKEFUN_ENV_URL'][7:].split(':')
 c=http.client.HTTPConnection(ho,int(po))
 def post(path,o):
  c.request('POST',path,json.dumps(o),{'Content-Type':'application/json'})
  r=c.getresponse();return r.status,json.loads(r.read())
 while 1:
  _,g=post('/game',{})
  if g.get('status')=='done':break
  if g.get('status')!='your_move':continue
  s=g['position'].split();B=[0]*4
  for i,ch in enumerate(s[0]):
   if ch!='.':B['bBwW'.index(ch)]|=1<<(2*i+((i//4)&1))
  sd=0 if s[1]=='b' else 1;q=int(s[2])
  m,ms=C(B,sd,q)
  if not ms:post('/resign',{'game':g['game']});continue
  for mv in ms:
   st,_=post('/move',{'game':g['game'],'move':''.join(chr(97+(x&7))+str((x>>3)+1) for x in mv[0])})
   if st==200:break
  else:post('/resign',{'game':g['game']})
main()
