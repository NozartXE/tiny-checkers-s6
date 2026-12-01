import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
PM=[0,2,4,7,11,16,22,30];PK=[0,2,4,6,6,4,2,0];CF=[0,1,2,2,2,2,1,0]
SB=[()]*32;SW=[()]*32;SK=[()]*32;JM=[()]*32;AD=[0]*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);a=[];b=[];c=[];j=[];d=0
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1=r+dr;f1=f+df
  if 0<=r1<8 and 0<=f1<8:
   t=r1*4+(f1>>1);c.append(t);d|=1<<t
   if dr>0:a.append(t)
   else:b.append(t)
   r2=r+2*dr;f2=f+2*df
   if 0<=r2<8 and 0<=f2<8:j.append((t,r2*4+(f2>>1)))
 SB[s]=tuple(a);SW[s]=tuple(b);SK[s]=tuple(c);JM[s]=tuple(j);AD[s]=d
PM=[PM[s>>2] for s in range(32)]
PK=[PK[s>>2]+CF[(s&3)*2+((s>>2)&1)] for s in range(32)]
N=[0];CAP=25000;DEP=9;TT={}
class Ab(Exception):pass
def nm(s):return"abcdefgh"[(s&3)*2+((s>>2)&1)]+str((s>>2)+1)
def parse(p):
 b=w=k=0
 for i,ch in enumerate(p[:32]):
  if ch!='.':
   m=1<<i
   if ch in'bB':b|=m
   else:w|=m
   if ch.isupper():k|=m
 return b,w,k,0 if p[33]=='b' else 1
def ev0(b,w,k):
 s=0
 for bits,tb,sg in((b&~k,PM,1),(b&k,PK,1),(w&~k,PM,-1),(w&k,PK,-1)):
  v=100 if tb is PM else 300;m=bits
  while m:
   q=(m&-m).bit_length()-1;m&=m-1;s+=sg*(v+tb[q if sg>0 else 31-q])
 return s
def jmps(b,w,k,sd,s,path,cm,out):
 foe=w if sd==0 else b;kg=(k>>s)&1;occ=b|w;f=0
 if AD[s]&foe:
  for o,l in JM[s]:
   if((foe>>o)&1) and not((occ>>l)&1):
    if not kg and((sd==0 and(l>>2)<(s>>2))or(sd==1 and(l>>2)>(s>>2))):continue
    f=1;nb=b;nw=w;nk=k
    if sd==0:nb^=(1<<s)|(1<<l);nw&=~(1<<o)
    else:nw^=(1<<s)|(1<<l);nb&=~(1<<o)
    if kg:nk^=(1<<s)|(1<<l)
    if not kg and((sd==0 and l>=28)or(sd==1 and l<4)):out.append((path+(l,),cm|(1<<o)));continue
    jmps(nb,nw,nk,sd,l,path+(l,),cm|(1<<o),out)
 if not f and len(path)>1:out.append((path,cm))
def gen(b,w,k,sd):
 own=b if sd==0 else w;occ=b|w;out=[];m=own
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;jmps(b,w,k,sd,q,(q,),0,out)
 if out:return out
 st=SB if sd==0 else SW;r=[];m=own
 while m:
  q=(m&-m).bit_length()-1;m&=m-1
  for t in(SK[q] if(k>>q)&1 else st[q]):
   if not((occ>>t)&1):r.append(((q,t),0))
 return r
def apply(b,w,k,sc,sd,p,c):
 a=p[0];z=p[-1];o=b if sd==0 else w;f=w if sd==0 else b;x=31 if sd else 0
 o^=(1<<a)|(1<<z);f&=~c;wk=(k>>a)&1
 if wk:k^=(1<<a)|(1<<z);d=PK[z^x]-PK[a^x]
 elif(sd==0 and z>=28)or(sd==1 and z<4):k|=1<<z;d=200+PK[z^x]-PM[a^x]
 else:d=PM[z^x]-PM[a^x]
 sc+=d if sd==0 else -d;m=c
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;qq=q^31^x
  v=300+PK[qq] if(k>>q)&1 else 100+PM[qq];sc+=v if sd==0 else -v
 return(o,f,k,sc)if sd==0 else(f,o,k,sc)
def ord(ms,bm):
 if bm:
  for i,(p,c) in enumerate(ms):
   if p==bm:ms.insert(0,ms.pop(i));break
 return ms
def srch(b,w,k,sc,sd,d,al,be,pl):
 N[0]+=1
 if N[0]>CAP:raise Ab
 if d==0:return sc if sd==0 else -sc
 ms=gen(b,w,k,sd)
 if not ms:return -90000+pl
 key=b|(w<<32)|(k<<64)|(sd<<96);e=TT.get(key);bm=None
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=al:return e[2]
  bm=e[3]
 ms=ord(ms,bm);ao=al;bv=-100000;bp=None
 for p,c in ms:
  nb,nw,nk,ns=apply(b,w,k,sc,sd,p,c)
  v=-srch(nb,nw,nk,ns,1-sd,d-1,-be,-al,pl+1)
  if v>bv:bv=v;bp=p
  if bv>al:al=bv
  if al>=be:break
 TT[key]=(d,0 if ao<bv<be else 1 if bv>=be else 2,bv,bp)
 return bv
def root(b,w,k,sc,sd):
 ms=gen(b,w,k,sd)
 if len(ms)==1:return ms[0][0]
 key=b|(w<<32)|(k<<64)|(sd<<96);e=TT.get(key)
 ms=ord(ms,e[3] if e else None)
 bv=-100000;bp=ms[0][0];N[0]=0
 for p,c in ms:
  nb,nw,nk,ns=apply(b,w,k,sc,sd,p,c)
  try:v=-srch(nb,nw,nk,ns,1-sd,DEP-1,-100000,100000,1)
  except Ab:v=ns if sd==0 else -ns
  if v>bv:bv=v;bp=p
 return bp
def post(p,body):
 r=u.Request(E+p,data=json.dumps(body).encode())
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:return{"status":"error"}
def main():
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   gn=g["game"];lm=g["legal_moves"]
   b,w,k,sd=parse(g["position"]);p=root(b,w,k,ev0(b,w,k),sd)
   g=post("/move",{"game":gn,"move":"".join(nm(s) for s in p)})
   if g.get("status")=="error":g=post("/move",{"game":gn,"move":lm[0]})
main()
