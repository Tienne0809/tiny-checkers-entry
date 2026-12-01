import json,os,sys,urllib.request as q
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
S=[[-1]*4 for _ in range(32)]
for a in range(32):
 r,f=a//4,(a&3)*2+(a//4&1)
 for d in range(4):
  x=1 if d<2 else-1;y=-1 if d%2==0 else 1;b,c=r+x,f+y
  if 0<=b<8 and 0<=c<8:S[a][d]=b*4+(c>>1)
A=[ord(c)-48 for c in"/848000/155247736::7;>>:?@@@000/"];B=[ord(c)-48 for c in"*03-063-06936<9339<63960-360-30*"]
U=[];T={};K={};H={};P=[[],[]];N=[0];L=[0]
class X(Exception):pass
def R(b):
 P[0]=[a for a,x in enumerate(b) if x and x<3];P[1]=[a for a,x in enumerate(b) if x>2]
def C(b,a,x,d,p,c,o,s):
 n=0
 for e in d:
  m=S[a][e];l=S[m][e]if m>=0 else-1
  if m>=0 and l>=0 and b[l]==0 and b[m] and(b[m]<3)!=(s>0):
   n=1;y=b[m];b[m]=0;p.append(l);c.append(m)
   if x%2 and(l>=28 if s>0 else l<4):o.append((tuple(p),tuple(c),1))
   else:C(b,l,x,d,p,c,o,s)
   p.pop();c.pop();b[m]=y
 if not n and c:o.append((tuple(p),tuple(c),0))
def G(b,s):
 C2=[];V=[]
 for a in P[0 if s>0 else 1]:
  x=b[a];d=(0,1,2,3)if x%2==0 else((0,1)if s>0 else(2,3));k=0;w=[]
  for e in d:
   m=S[a][e];l=S[m][e]if m>=0 else-1
   if m>=0 and l>=0 and b[l]==0 and b[m] and(b[m]<3)!=(s>0):k=1;break
   t=S[a][e]
   if t>=0 and b[t]==0 and not C2:w.append(((a,t),(),1 if x%2 and(t>=28 if s>0 else t<4)else 0))
  if k:
   z=[];C(b,a,x,d,[a],[],z,s);C2+=z
  elif not C2:V+=w
 return C2 or V
def F(b,m,s):
 p,c,w=m;h,t=p[0],p[-1];y=b[h];b[h]=0;D=P[0 if s>0 else 1];D[D.index(h)]=t;E2=P[1 if s>0 else 0];v=[]
 for z in c:v.append(b[z]);b[z]=0;E2.remove(z)
 b[t]=(2 if s>0 else 4)if w else y;U.append((h,y,t,c,tuple(v),s))
def V(b):
 h,y,t,c,v,s=U.pop();b[t]=0;b[h]=y;D=P[0 if s>0 else 1];D[D.index(t)]=h;E2=P[1 if s>0 else 0]
 for z,w in zip(c,v):b[z]=w;E2.append(z)
def e(b,s):
 m=p=0
 for a in P[0]:
  x=b[a];m+=100 if x==1 else 175;p+=A[a]if x==1 else B[a]
 for a in P[1]:
  x=b[a];m-=100 if x==3 else 175;p-=A[31-a]if x==3 else B[31-a]
 z=len(P[0])+len(P[1]);return s*(m+p+int(m*(24-z)/96))
def O(b,m,t,y):
 def k(v):
  r=0
  if v==t:r+=100000
  for c in v[1]:r+=3 if b[c]%2==0 else 1
  if v[2]:r+=5
  if v in K.get(y,()):r+=4
  return r+H.get((v[0][0],v[0][-1]),0)//64
 return sorted(m,key=k,reverse=True)
def Z(b,s,d,a,z,q,p,y):
 N[0]+=1
 if N[0]>L[0]:raise X
 if q>=40 or p>=400:return 0
 m=G(b,s)
 if not m:return-100000+y
 if d<=0 and not m[0][1]:return e(b,s)
 k=bytes(b)+bytes([s>0,q,p*(p>270)]);v=T.get(k);t=None
 if v:
  if v[0]>=d:
   c,h=v[1],v[2]
   if h==0 or(h==1 and c>=z)or(h==2 and c<=a):return c
  t=v[3]
 m=O(b,m,t,y);a0=a;w=-100001;W=m[0]
 for v in m:
  F(b,v,s);c=-Z(b,-s,d-1,-z,-a,0 if v[1] else q+1,p+1,y+1);V(b)
  if c>w:w,W=c,v
  if c>a:a=c
  if a>=z:
   if not v[1] and not v[2]:
    l=K.setdefault(y,[])
    if v not in l:l.insert(0,v);del l[2:]
    h=(v[0][0],v[0][-1]);H[h]=min(H.get(h,0)+d*d,100000)
   break
 if abs(w)<90000:
  T[k]=(d,w,0 if a0<w<z else(1 if w>=z else 2),W)
  if len(T)>400000:T.clear()
 return w
def D(g):
 t=g["position"].split();b=bytearray(".bBwW".find(c)for c in t[0]);s=1 if t[1]=="b" else-1;q,p=int(t[2]),g["plies"];l=g["legal_moves"]
 if len(l)==1:return l[0]
 R(b);m=G(b,s);n=len(P[0])+len(P[1]);L[0]=10000 if n>16 else 17000 if n>8 else 30000;N[0]=0;B2=m[0];c=[0]*len(m)
 try:
  for d in range(1,17):
   a=-100001
   for i,v in enumerate(m):
    F(b,v,s);c[i]=-Z(b,-s,d-1,-100001,-a,0 if v[1] else q+1,p+1,1);V(b)
    if c[i]>a:a=c[i]
   m=[v for _,v in sorted(zip(c,m),key=lambda x:-x[0])];c=sorted(c,reverse=True);B2=m[0]
   if c[0]>=99900:break
 except X:pass
 t="".join(chr(97+(i%4)*2+(i//4&1))+str(i//4+1)for i in B2[0]);return t if t in l else l[0]
def W(p,y):
 try:
  with q.urlopen(q.Request(E+p,json.dumps(y).encode(),{"content-type":"application/json"}))as v:return json.load(v)
 except Exception as e:sys.exit(e)
def M():
 while 1:
  g=W("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   try:g=W("/move",{"game":g["game"],"move":D(g)})
   except SystemExit:g=W("/move",{"game":g["game"],"move":g["legal_moves"][0]})
if __name__=="__main__":M()
