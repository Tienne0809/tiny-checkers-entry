import json,os,sys,urllib.request as q
E=os.environ["MAKEFUN_ENV_URL"]
KV=190
BG=(15000,25500,45000)
def _mk():
 D=((1,-1),(1,1),(-1,-1),(-1,1));S=[];J=[];PM=[];PK=[]
 def L(r,f):
  return r*4+(f>>1)if 0<=r<8 and 0<=f<8 else-1
 for a in range(32):
  r,f=a//4,(a&3)*2+(a//4&1)
  S.append([L(r+x,f+y)for x,y in D])
  J.append([L(r+2*x,f+2*y)for x,y in D])
  v=(0,0,2,4,7,11,16,0)[r]+(3 if 1<r<6 and 1<f<6 else 0)-(f in(0,7))
  if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
  PM.append(v);PK.append(3*(min(f,7-f)+min(r,7-r))-6)
 return S,J,PM,PK
S,J,PM,PK=_mk()
TT={};PL=[[],[]];ST=[];NL=[0,0];SC=[0]*3
class TO(Exception):pass
def C(b,a,x,d,p,c,o,s):
 n=0
 for e in d:
  m=S[a][e]
  l=J[a][e]
  if m>=0 and l>=0 and b[l]==0 and b[m]and(b[m]<3)!=(s>0):
   n=1
   y=b[m]
   b[m]=0
   p.append(l);c.append(m)
   if x%2 and(l>=28 if s>0 else l<4):o.append((tuple(p),tuple(c),1))
   else:C(b,l,x,d,p,c,o,s)
   p.pop();c.pop()
   b[m]=y
 if not n and c:o.append((tuple(p),tuple(c),0))
def G(b,s):
 ca=[]
 own=PL[0 if s>0 else 1]
 for a in own:C(b,a,b[a],(0,1,2,3)if b[a]%2==0 else((0,1)if s>0 else(2,3)),[a],[],ca,s)
 if ca:return ca
 qu=[]
 for a in own:
  x=b[a]
  for e in(0,1,2,3)if x%2==0 else((0,1)if s>0 else(2,3)):
   m=S[a][e]
   if m>=0 and b[m]==0:qu.append(((a,m),(),1 if x%2 and(m>=28 if s>0 else m<4)else 0))
 return qu
def AJ(x,a,f):
 mn=x&1;sg=1 if x<3 else-1
 SC[0]+=f*(100 if mn else KV)*sg
 SC[1]+=f*sg*(PM if mn else PK)[a if sg>0 else 31-a]
def do(b,m,s):
 p,c,w=m
 h,t=p[0],p[-1]
 y=b[h]
 AJ(y,h,-1)
 b[h]=0
 own,foe=(PL[0],PL[1])if s>0 else(PL[1],PL[0])
 own[own.index(h)]=t
 tk=[]
 for z in c:
  v=b[z]
  tk.append(v);AJ(v,z,-1);b[z]=0;foe.remove(z);SC[2]-=1
 ny=(2 if s>0 else 4)if w else y
 AJ(ny,t,1)
 b[t]=ny
 ST.append((h,y,t,c,tuple(tk),s))
def un(b):
 h,y,t,c,tk,s=ST.pop()
 ny=b[t]
 AJ(ny,t,-1)
 b[t]=0
 AJ(y,h,1)
 b[h]=y
 own,foe=(PL[0],PL[1])if s>0 else(PL[1],PL[0])
 own[own.index(t)]=h
 for z,v in zip(c,tk):
  AJ(v,z,1);b[z]=v;foe.append(z);SC[2]+=1
def ab(b,s,d,al,be,qu,pl,ply):
 NL[0]+=1
 if NL[0]>NL[1]:raise TO
 if qu>=40 or pl>=400:return 0
 m=G(b,s)
 if not m:return-100000+ply
 if d<=0 and not m[0][1]:return s*(SC[0]+SC[1]+int(SC[0]*(24-SC[2])/96))
 key=(int.from_bytes(b)<<7)|qu|(64 if s<0 else 0)
 hit=TT.get(key)
 tm=hit[3]if hit else None
 if hit and hit[0]>=d and(hit[2]==0 or(hit[2]==1 and hit[1]>=be)or(hit[2]==2 and hit[1]<=al)):return hit[1]
 out=[]
 for v in m:
  r=10**6 if v==tm else 0
  for c in v[1]:r+=100+200*(b[c]%2==0)
  out.append((r,v))
 m=[v for _,v in sorted(out,key=lambda t:-t[0])]
 a0=al
 best=-100001
 bm=m[0]
 for v in m:
  do(b,v,s)
  cur=-ab(b,-s,d-1,-be,-al,0 if v[1]else qu+1,pl+1,ply+1)
  un(b)
  if cur>best:best,bm=cur,v
  if cur>al:al=cur
  if al>=be:break
 if abs(best)<90000:
  TT[key]=(d,best,0 if a0<best<be else(1 if best>=be else 2),bm)
  if len(TT)>300000:TT.clear()
 return best
def D(g):
 t=g["position"].split()
 b=bytearray(".bBwW".find(c)for c in t[0])
 s=1 if t[1]=="b"else-1
 qu,pl=int(t[2]),g["plies"]
 l=g["legal_moves"]
 if len(l)==1:return l[0]
 PL[0]=[a for a,x in enumerate(b)if 0<x<3]
 PL[1]=[a for a,x in enumerate(b)if x>2]
 SC[0]=SC[1]=0
 SC[2]=len(PL[0]+PL[1])
 for a in PL[0]+PL[1]:AJ(b[a],a,1)
 m=G(b,s)
 NL[1]=BG[0]if SC[2]>16 else BG[1]if SC[2]>8 else BG[2]
 NL[0]=0
 m=[[0,v]for v in m]
 best=m[0][1]
 try:
  for d in range(1,25):
   al=-100001
   for p in m:
    do(b,p[1],s)
    p[0]=-ab(b,-s,d-1,-100001,-al,0 if p[1][1]else qu+1,pl+1,1)
    un(b)
    if p[0]>al:al=p[0]
   m.sort(key=lambda p:-p[0])
   best=m[0][1]
   if m[0][0]>=99900:break
 except TO:pass
 o="".join(chr(97+(i%4)*2+(i//4&1))+str(i//4+1)for i in best[0])
 return o if o in l else l[0]
def W(p,y):
 try:return json.load(q.urlopen(q.Request(E+p,json.dumps(y).encode(),{"content-type":"application/json"})))
 except Exception:sys.exit(1)
def M():
 while 1:
  g=W("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   try:g=W("/move",{"game":g["game"],"move":D(g)})
   except SystemExit:g=W("/move",{"game":g["game"],"move":g["legal_moves"][0]})
if __name__=="__main__":M()
