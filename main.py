import json,os
from http.client import HTTPConnection as HC
_e=os.environ["MAKEFUN_ENV_URL"].split("/")[2].split(":")
_H=_e[0];_P=int(_e[1]) if len(_e)>1 else 80
NM=[];ST=[];JP=[]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|((s>>2)&1)
 NM.append("abcdefgh"[f]+str(r+1));st=[];jp=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r1,f1,r2,f2=r+dr,f+df,r+2*dr,f+2*df
  t=r1*4+(f1>>1) if 0<=r1<8 and 0<=f1<8 else -1
  st.append(t);jp.append((t,r2*4+(f2>>1) if 0<=r2<8 and 0<=f2<8 else -1))
 ST.append(st);JP.append(jp)
PD={1:(0,1),-1:(2,3),2:(0,1,2,3),-2:(0,1,2,3)}
V={".":0,"b":1,"B":2,"w":-1,"W":-2}
I=10**9;TT={};KL={};HS={};ND=[0];BUD=[11000]
def jc(b,s,p,pa,cl,o):
 f=0
 for d in PD[p]:
  m,l=JP[s][d]
  if l>=0 and not b[l] and b[m]*p<0:
   f=1;cp=b[m];b[m]=0;b[s]=0;b[l]=p
   if p==1 and l>27 or p==-1 and l<4:o.append((pa+(l,),cl+((m,cp),)))
   else:jc(b,l,p,pa+(l,),cl+((m,cp),),o)
   b[m]=cp;b[s]=p;b[l]=0
 if not f and len(pa)>1:o.append((pa,cl))
def gen(b,sd):
 o=[];q=[]
 for s in range(32):
  p=b[s]
  if p*sd>0:
   jc(b,s,p,(s,),(),o)
   for d in PD[p]:
    t=ST[s][d]
    if t>=0 and not b[t]:q.append(((s,t),()))
 return o or q
def do(b,m):
 pa,cl=m;s,e=pa[0],pa[-1];p=b[s];b[s]=0
 for q,cp in cl:b[q]=0
 b[e]=p*2 if p==1 and e>27 or p==-1 and e<4 else p
 return p
def un(b,m,p):
 pa,cl=m;b[pa[0]]=p;b[pa[-1]]=0
 for q,cp in cl:b[q]=cp
def ev(b,sd):
 s=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r=i>>2;f=((i&3)<<1)|(r&1);sg=1 if p>0 else -1
  if abs(p)==1:s+=sg*(100+7*(r if sg>0 else 7-r)+(4 if 1<f<6 else 0))
  else:s+=sg*(295+(6 if 0<r<7 and 0<f<7 else 0))
 mo=0
 for sd2 in(1,-1):
  for s2 in range(32):
   p=b[s2]
   if p*sd2>0:
    for d in PD[p]:
     t=ST[s2][d]
     if t>=0 and not b[t]:mo+=sd2
     else:
      m,l=JP[s2][d]
      if l>=0 and not b[l] and b[m]*p<0:mo+=sd2
 s+=3*mo
 if n<15:s+=s*(15-n)//48
 return s*sd
def od(ms,ply,tm=None):
 kl=KL.get(ply,())
 return sorted(ms,key=lambda m:HS.get((m[0][0],m[0][-1]),0)+(1000000+sum(100*abs(cp) for _,cp in m[1]) if m[1] else 0)+(500000 if m in kl else 0)+(10000000 if m==tm else 0),reverse=True)
class TO(Exception):pass
def sr(b,sd,d,a,be,ply,nc):
 ND[0]+=1
 if ND[0]>BUD[0]:raise TO
 if nc>=40:return 0
 tm=None
 if d>0:
  k=(tuple(b),sd);e=TT.get(k)
  if e:
   tm=e[3]
   if e[0]>=d:
    if e[2]==0:return e[1]
    if e[2]==1:a=max(a,e[1])
    else:be=min(be,e[1])
    if a>=be:return e[1]
 ms=gen(b,sd)
 if d<=0:
  if not ms or not ms[0][1]:return ev(b,sd)
 elif not ms:return -100000+ply
 bs=-I;bm=None;a0=a
 for m in od(ms,ply,tm):
  p=do(b,m);v=-sr(b,-sd,d-1,-be,-a,ply+1,0 if m[1] else nc+1);un(b,m,p)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:
    kl=KL.setdefault(ply,[]);kl.append(m);del kl[:-2]
    ky=(m[0][0],m[0][-1]);HS[ky]=HS.get(ky,0)+d*d
   break
 if d>0:TT[k]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def pick(b,sd,nc,pl):
 ms=gen(b,sd)
 if len(ms)==1:return ms[0]
 BUD[0]=(14500,12500,10500,9000,7500)[min(4,pl//50)]
 ND[0]=0;bs=ms[0]
 try:
  for d in range(1,60):
   a=-I;bm=bs
   for m in od(ms,0,bs):
    p=do(b,m);v=-sr(b,-sd,d-1,-I,-a,1,0 if m[1] else nc+1);un(b,m,p)
    if v>a:a=v;bm=m
   bs=bm
 except TO:pass
 return bs
C=None
def post(pa,bo):
 global C
 da=json.dumps(bo).encode()
 for _ in range(4):
  try:
   if C is None:C=HC(_H,_P,timeout=30)
   C.request("POST",pa,da,{"Content-Type":"application/json"})
   r=C.getresponse()
   if r.status>=400:return None
   return json.loads(r.read())
  except Exception:
   C=None
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 while g and g.get("status")=="your_move":
  t=g["position"].split();b=[V[c] for c in t[0]]
  m=pick(b,1 if t[1]=="b" else -1,int(t[2]),g["plies"])
  s="".join(NM[x] for x in m[0])
  g2=post("/move",{"game":g["game"],"move":s if s in g["legal_moves"] else g["legal_moves"][0]})
  g=g2 or post("/game",{})
  if g2 is None and g and g.get("status")=="your_move":g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
