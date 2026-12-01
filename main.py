import json,os
from urllib.request import Request,urlopen
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urlopen(q) as r:return json.load(r)
M=0xFFFFFFFF;A=0x1010101;H=A<<7;E=0xF0F0F0F;O=~E&M
N=[];J=[]
P=[3,0,0,3,1,3,3,1,4,10,10,4,7,13,13,7,10,16,16,10,13,19,19,13,16,18,18,16,19,21,21,19]
def t(a,b):return(8*a+b-a%2)//2 if 0<=a<8 and 0<=b<8 else -1
for s in range(32):
 r=s//4;f=2*(s%4)+r%2
 N+=[(t(r+1,f+1),t(r+1,f-1),t(r-1,f+1),t(r-1,f-1))];J+=[(t(r+2,f+2),t(r+2,f-2),t(r-2,f+2),t(r-2,f-2))]
B=[1<<s for s in range(32)]
def bt(n):
 while n:
  l=n&-n;yield l.bit_length()-1;n^=l
def do(bm,bk,wm,wk,bl,m):
 p,c=m;s=p[0];e=p[-1];X=[bm,bk];Y=[wm,wk]
 if not bl:X,Y=Y,X
 i=0 if X[0]>>s&1 else 1;X[i]^=B[s]
 X[1 if (bl and e>=28) or (not bl and e<=3) else i]|=B[e]
 Y[0]&=~c;Y[1]&=~c
 return(*X,*Y)if bl else(*Y,*X)
def cf(s,k,bm,bk,wm,wk,bl,path,caps,out):
 f=0;oc=bm|bk|wm|wk
 for d in range(4):
  if not k and (d>1)==bl:continue
  l=J[s][d];m=N[s][d]
  if l<0 or oc>>l&1:continue
  if not (((wm|wk) if bl else (bm|bk))>>m&1):continue
  f=1
  if not k and ((bl and l>=28) or (not bl and l<=3)):out.append((path+(l,),caps|B[m]))
  else:cf(l,k,*do(bm,bk,wm,wk,bl,((s,l),B[m])),bl,path+(l,),caps|B[m],out)
 if not f and len(path)>1:out.append((path,caps))
def cp(bm,bk,wm,wk,bl):
 mm,kk=(bm,bk) if bl else (wm,wk);o=[]
 for s in bt(mm|kk):cf(s,kk>>s&1,bm,bk,wm,wk,bl,(s,),0,o)
 return o
def gn(bm,bk,wm,wk,bl):
 o=cp(bm,bk,wm,wk,bl)
 if o:return o
 mm,kk=(bm,bk) if bl else (wm,wk);oc=bm|bk|wm|wk
 for s in bt(mm|kk):
  k=kk>>s&1
  for d in range(4):
   if not k and (d>1)==bl:continue
   l=N[s][d]
   if l>=0 and not oc>>l&1:o.append(((s,l),0))
 return o
def ev(bm,bk,wm,wk):
 s=100*(bm.bit_count()-wm.bit_count())+150*(bk.bit_count()-wk.bit_count())
 for b in bt(bm):s+=P[b]
 for b in bt(wm):s-=P[31-b]
 s+=2*((bk&0x666600).bit_count()-(wk&0x666600).bit_count())
 n=(bm|bk|wm|wk).bit_count()
 return s+s*(24-n)//64
mk=lambda m:m[1].bit_count()
U1=lambda p:((p&~H&E)<<4|(p&~H&O)<<5)|((p&~A&E)<<3|(p&~A&O)<<4)
D1=lambda p:((p&~H&E)>>4|(p&~H&O)>>3)|((p&~A&E)>>5|(p&~A&O)>>4)
def hq(bm,bk,wm,wk,bl):
 if bl:d=U1(bm|bk)|D1(bk)
 else:d=D1(wm|wk)|U1(wk)
 return d&M&~(bm|bk|wm|wk)!=0
INF=10**9;TT={};C=[0,2500]
class S(Exception):pass
def sr(bm,bk,wm,wk,bl,dep,al,be,ply,ncp,pl):
 C[0]+=1
 if C[0]>C[1]:raise S
 if ncp>=40 or pl>=400:return 0
 if dep<=0:
  st=ev(bm,bk,wm,wk)
  if not bl:st=-st
  if st>=be:return be
  if st>al:al=st
  ms=cp(bm,bk,wm,wk,bl)
  if not ms:return -99999+ply if not hq(bm,bk,wm,wk,bl) else al
  bs=al;bv=None
 else:
  ms=gn(bm,bk,wm,wk,bl)
  if not ms:return -99999+ply
  k=(bm,bk,wm,wk,bl,ncp);e=TT.get(k);a0=al;b0=be
  if e and e[0]>=dep:
   if e[2]==0:return e[1]
   if e[2]==1:al=max(al,e[1])
   else:be=min(be,e[1])
   if al>=be:return e[1]
  bs=-INF;bv=None
 ms.sort(key=mk,reverse=True)
 if dep>0 and e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 for m in ms:
  sc=-sr(*do(bm,bk,wm,wk,bl,m),not bl,dep-1,-be,-al,ply+1,0 if m[1] else ncp+1,pl+1)
  if sc>bs:bs=sc;bv=m
  if bs>al:al=bs
  if al>=be:break
 if dep>0:
  if len(TT)>1e5:TT.clear()
  TT[k]=(dep,bs,1 if bs>=b0 else 2 if bs<=a0 else 0,bv)
 return bs
def ch(bm,bk,wm,wk,bl,ncp,pl):
 ms=gn(bm,bk,wm,wk,bl)
 if len(ms)==1:return ms[0]
 C[0]=0;C[1]=10000-pl*20
 ms.sort(key=mk,reverse=True)
 best=ms[0]
 for dep in range(2,13):
  try:
   al=-INF;bb=ms[0]
   for m in ms:
    sc=-sr(*do(bm,bk,wm,wk,bl,m),not bl,dep-1,-INF,-al,1,0 if m[1] else ncp+1,pl+1)
    if sc>al:al=sc;bb=m
   best=bb;ms.remove(bb);ms.insert(0,bb)
  except S:break
 return best
def pr(p):
 a=p.split();R=[0,0,0,0]
 for i,c in enumerate(a[0]):
  if c!='.':R['bBwW'.index(c)]|=B[i]
 return R[0],R[1],R[2],R[3],a[1]=='b',int(a[2])
def nm(s):return chr(97+2*(s%4)+(s//4)%2)+str(s//4+1)
def main():
 while(g:=post("/game",{}))["status"]!="done":
  while g["status"]=="your_move":
   bm,bk,wm,wk,bl,ncp=pr(g["position"])
   mv=ch(bm,bk,wm,wk,bl,ncp,g["plies"])
   g=post("/move",{"game":g["game"],"move":"".join(nm(s) for s in mv[0])})
main()
