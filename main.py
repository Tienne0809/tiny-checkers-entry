import json,os,sys,urllib.request as q
E=os.getenv("MAKEFUN_ENV_URL")or sys.exit(1)
KV=175
S=[[-1]*4 for _ in range(32)]
for a in range(32):
 r,f=a//4,(a&3)*2+(a//4&1)
 for d in range(4):
  x=1 if d<2 else-1;y=-1 if d%2==0 else 1;b,c=r+x,f+y
  if 0<=b<8 and 0<=c<8:S[a][d]=b*4+(c>>1)
PM=[ord(c)-48 for c in"5775355368869;;9<>><?AA?BDDBEGGE"]
PK=[ord(c)-48 for c in"02201331244246644664244213310220"]
PL=[[],[]];TT={};KL={};HS={};NL=[0,0];ST=[]
class TO(Exception):pass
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
 ca=[];qu=[]
 for a in PL[0 if s>0 else 1]:
  x=b[a];d=(0,1,2,3)if x%2==0 else((0,1)if s>0 else(2,3));k=0;w=[]
  for e in d:
   m=S[a][e];l=S[m][e]if m>=0 else-1
   if m>=0 and l>=0 and b[l]==0 and b[m] and(b[m]<3)!=(s>0):k=1;break
   if m>=0 and b[m]==0 and not ca:w.append(((a,m),(),1 if x%2 and(m>=28 if s>0 else m<4)else 0))
  if k:C(b,a,x,d,[a],[],ca,s)
  elif not ca:qu+=w
 return ca or qu
def do(b,m,s):
 p,c,w=m;h,t=p[0],p[-1];y=b[h];b[h]=0;own=PL[0 if s>0 else 1];own[own.index(h)]=t;foe=PL[1 if s>0 else 0];tk=[]
 for z in c:tk.append(b[z]);b[z]=0;foe.remove(z)
 b[t]=(2 if s>0 else 4)if w else y;ST.append((h,y,t,c,tuple(tk),s))
def un(b):
 h,y,t,c,tk,s=ST.pop();b[t]=0;b[h]=y;own=PL[0 if s>0 else 1];own[own.index(t)]=h;foe=PL[1 if s>0 else 0]
 for z,v in zip(c,tk):b[z]=v;foe.append(z)
def e(b,s):
 m=p=0
 for a in PL[0]:
  x=b[a];m+=100 if x==1 else KV;p+=PM[a]if x==1 else PK[a]
 for a in PL[1]:
  x=b[a];m-=100 if x==3 else KV;p-=PM[31-a]if x==3 else PK[31-a]
 z=m+p+int(m*(24-len(PL[0]+PL[1]))/96);return s*z
def O(b,m,tm,ply):
 def sc(v):
  r=0
  if v==tm:r+=10**6
  for c in v[1]:r+=100+200*(b[c]%2==0)
  if v in KL.get(ply,()):r+=40
  return r+HS.get((v[0][0],v[0][-1]),0)//64
 return sorted(m,key=sc,reverse=True)
def ab(b,s,d,al,be,qu,pl,ply):
 NL[0]+=1
 if NL[0]>NL[1]:raise TO
 if qu>=40 or pl>=400:return 0
 m=G(b,s)
 if not m:return-100000+ply
 if d<=0 and not m[0][1]:return e(b,s)
 key=bytes(b)+bytes([s>0,qu]);hit=TT.get(key);tm=None
 if hit:
  if hit[0]>=d:
   v,fl=hit[1],hit[2]
   if fl==0 or(fl==1 and v>=be)or(fl==2 and v<=al):return v
  tm=hit[3]
 m=O(b,m,tm,ply);a0=al;best=-100001;bm=m[0]
 for v in m:
  do(b,v,s);cur=-ab(b,-s,d-1,-be,-al,0 if v[1] else qu+1,pl+1,ply+1);un(b)
  if cur>best:best,bm=cur,v
  if cur>al:al=cur
  if al>=be:
   if not v[1] and not v[2]:
    kl=KL.setdefault(ply,[])
    if v not in kl:kl.insert(0,v);del kl[2:]
    h=(v[0][0],v[0][-1]);HS[h]=min(HS.get(h,0)+d*d,100000)
   break
 if abs(best)<90000:
  TT[key]=(d,best,0 if a0<best<be else(1 if best>=be else 2),bm)
  if len(TT)>400000:TT.clear()
 return best
def D(g):
 t=g["position"].split();b=bytearray(".bBwW".find(c)for c in t[0]);s=1 if t[1]=="b" else-1;qu,pl=int(t[2]),g["plies"];l=g["legal_moves"]
 if len(l)==1:return l[0]
 PL[0]=[a for a,x in enumerate(b) if 0<x<3];PL[1]=[a for a,x in enumerate(b) if x>2]
 m=G(b,s);n=len(PL[0]+PL[1]);NL[1]=12500 if n>16 else 21250 if n>8 else 37500;NL[0]=0
 c=[0]*len(m);best=m[0]
 try:
  for d in range(1,19):
   al=-100001
   for i,v in enumerate(m):
    do(b,v,s);c[i]=-ab(b,-s,d-1,-100001,-al,0 if v[1] else qu+1,pl+1,1);un(b)
    if c[i]>al:al=c[i]
   o=sorted(range(len(m)),key=lambda i:-c[i]);m=[m[i] for i in o];c=[c[i] for i in o];best=m[0]
 except TO:pass
 o="".join(chr(97+(i%4)*2+(i//4&1))+str(i//4+1)for i in best[0]);return o if o in l else l[0]
def W(p,y):
 try:
  with q.urlopen(q.Request(E+p,json.dumps(y).encode(),{"content-type":"application/json"}))as v:return json.load(v)
 except Exception:sys.exit(1)
def M():
 while 1:
  g=W("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   try:g=W("/move",{"game":g["game"],"move":D(g)})
   except SystemExit:g=W("/move",{"game":g["game"],"move":g["legal_moves"][0]})
if __name__=="__main__":M()
