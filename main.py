import os,json,urllib.request as q
U=os.environ['MAKEFUN_ENV_URL']
def P(p,d):
 r=q.Request(U+'/'+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(q.urlopen(r,timeout=9))
def S(r,f):
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and (f-(r&1))%2==0 else -1
J=[[]for _ in range(32)];T=[[]for _ in range(32)]
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1)
 for a in(1,-1):
  for b in(1,-1):
   j=S(r+a,f+b)
   if j>=0:T[i].append((j,a))
   j=S(r+2*a,f+2*b);m=S(r+a,f+b)
   if j>=0:J[i].append((j,m,a))
PM=tuple(100+(i//4)*6+(3 if 2*(i%4)+(i//4&1)in(3,4) else 0)for i in range(32))
PK=tuple(7-abs(4*(i%4)+2*(i//4&1)-7)for i in range(32))
def jp(b,i,s,pa,ca,o):
 k=abs(b[i])==2;f=0
 for j,m,a in J[i]:
  if b[j]==0 and b[m]*s<0 and(a*s>0 or k):
   f=1;p=b[i];v=b[m];b[m]=0;b[i]=0;b[j]=p
   if abs(p)==1 and j//4==(7 if s>0 else 0):
    b[j]=2*s;o.append((pa+(j,),ca+(m,)))
   else:jp(b,j,s,pa+(j,),ca+(m,),o)
   b[j]=0;b[i]=p;b[m]=v
 if not f and ca:o.append((pa,ca))
def gc(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for j,m,a in J[i]:
    if b[j]==0 and b[m]*s<0 and(a*s>0 or abs(p)==2):
     jp(b,i,s,(i,),(),o);break
 return o
def gn(b,s):
 o=gc(b,s)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   k=abs(p)==2
   for j,a in T[i]:
    if b[j]==0 and(a*s>0 or k):o.append(((i,j),()))
 return o
def ap(b,m,s):
 p=b[m[0][0]]
 for c in m[1]:b[c]=0
 b[m[0][0]]=0;e=m[0][-1]
 b[e]=2*s if abs(p)==1 and e//4==(7 if s>0 else 0) else p
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p>0:t+=PM[i] if p==1 else 300+PK[i]
   elif p<0:t-=PM[31-i] if p==-1 else 300+PK[31-i]
 return (t+t*(24-n)//80)*s+2
N=0;BU=12000;TT={}
class A(Exception):pass
def qs(b,s,a,be,pl):
 global N
 N+=1
 if N>BU:raise A
 if pl>20:return ev(b,s)
 ms=gc(b,s)
 if ms:
  v=ev(b,s)
  if v>=be:return v
  if v>a:a=v
  for m in ms:
   c=b[:];ap(c,m,s);v=-qs(c,-s,-be,-a,pl+1)
   if v>=be:return v
   if v>a:a=v
  return a
 for i,p in enumerate(b):
  if p*s>0:
   k=abs(p)==2
   for j,dr in T[i]:
    if b[j]==0 and(dr*s>0 or k):return ev(b,s)
 return -99999+pl
def ns(b,s,d,a,be,pl):
 global N
 N+=1
 if N>BU:raise A
 if d<=0:return qs(b,s,a,be,pl)
 ms=gn(b,s)
 if not ms:return -99999+pl
 k=(tuple(b),s)
 e=TT.get(k);bm=None
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:be=min(be,e[1])
   if a>=be:return e[1]
  bm=e[3]
 if ms[0][1]:ms.sort(key=lambda m:-sum(abs(b[c])for c in m[1]))
 if bm in ms:ms.remove(bm);ms.insert(0,bm)
 al=a;bv=-10**9
 for x,m in enumerate(ms):
  c=b[:];ap(c,m,s)
  if x>2 and not m[1] and d>2:
   v=-ns(c,-s,d-2,-be,-a,pl+1)
   if v>a:v=-ns(c,-s,d-1,-be,-a,pl+1)
  else:v=-ns(c,-s,d-1,-be,-a,pl+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,bv,2 if bv<=al else 1 if bv>=be else 0,bm)
 return bv
def rt(b,s):
 global N
 ms=gn(b,s)
 if len(ms)==1:return ms[0]
 bm=ms[0]
 for d in range(1,40):
  N=0
  try:
   a=-10**9;bb=None
   if ms[0][1]:ms.sort(key=lambda m:-sum(abs(b[c])for c in m[1]))
   if bm in ms:ms.remove(bm);ms.insert(0,bm)
   for m in ms:
    c=b[:];ap(c,m,s);v=-ns(c,-s,d-1,-10**9,-a,1)
    if v>a:a=v;bb=m
   if bb:bm=bb
  except A:break
 return bm
def nm(i):
 r=i//4;f=2*(i%4)+(r&1)
 return chr(97+f)+str(r+1)
def main():
 n=0
 while 1:
  d=P('game',{})
  if d.get('status')=='done':break
  if d.get('status')!='your_move':
   n+=1
   if n>30:break
   continue
  n=0;g=d['game']
  while d.get('status')=='your_move':
   z=d['position'].split();b=[0]*32
   for i,ch in enumerate(z[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
   s=1 if z[1]=='b' else -1
   m=rt(b,s);mv=''.join(nm(i)for i in m[0])
   lg=d.get('legal_moves') or []
   if lg and mv not in lg:mv=lg[0]
   d=P('move',{'game':g,'move':mv})
main()
