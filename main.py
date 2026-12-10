import os
D=os.environ.get('MAKEFUN_INPUT_DIR') or ('/input' if os.path.isdir('/input') else 'input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR') or ('/output' if os.path.isdir('/output') else 'output')
f=os.listdir(D)[0]
nums=list(map(int,open(D+'/'+f,'rb').read().split()))
out=[];p=1;SC={};SV={}
def C(it,W,V):
 B=V.bit_length()+1;Bm=B-1
 e=SC.get((W,B))
 if e is None:
  bits=(W+1)*B;ON=((1<<bits)-1)//((1<<B)-1);e=SC[(W,B)]=(ON,ON<<Bm,(1<<bits)-1,{})
 ON,H,TOP,MK=e;mg=MK.get;dp=0
 for w,v in it:
  if w>W or not v:continue
  e2=mg(w)
  if e2 is None:
   sh=w*B;e2=MK[w]=(sh,TOP^((1<<sh)-1))
  sh,hm=e2
  s=((dp<<sh)+v*ON)&hm;g=(s+H-dp)&H;dp^=(dp^s)&(g-(g>>Bm))
 return (dp>>(W*B))&((1<<B)-1)
def Vv(it,W,V):
 B=(2*W+1).bit_length()+1;Bm=B-1
 e=SV.get((V,B))
 if e is None:
  bits=(V+1)*B;ON=((1<<bits)-1)//((1<<B)-1);e=SV[(V,B)]=(ON,ON<<Bm,(1<<bits)-1)
 ON,H,TOP=e;CAP=W+1;CO=CAP*ON;dp=CO-CAP
 G={}
 for w,v in it:
  if v and w<=W:G.setdefault(v,[]).append(w)
 MK={};mg=MK.get
 for v,ws in G.items():
  ws.sort();base=dp;ts=0;sh=0;vb=v*B
  for w in ws:
   ts+=w
   if ts>W:break
   sh+=vb
   e2=mg(sh)
   if e2 is None:
    L=(1<<sh)-1;e2=MK[sh]=(TOP^L,CO&L)
   hm,lf=e2
   s=(((base<<sh)+ts*ON)&hm)|lf;g=(dp+H-s)&H;m=g-(g>>Bm);dp=(s&m)|(dp&~m)
 return ((((W*ON+H)-dp)&H).bit_length()-1)//B
def P(it,W,cap):
 F=[(0,0)]
 for w,v in it:
  F=F+[(x+w,y+v) for x,y in F if x+w<=W];F.sort()
  nf=[];ap=nf.append;b=-1
  for x,y in F:
   if y>b:b=y;ap((x,y))
  F=nf
  if len(F)>cap:return -1
 return F[-1][1]
def M(it,W):
 from itertools import accumulate
 from bisect import bisect_right as br
 VB=sum(v for w,v in it).bit_length();MASK=(1<<VB)-1;h=len(it)//2
 def subs(part):
  L=[0]
  for w,v in part:
   k=(w<<VB)|v;L+=list(map(k.__add__,L))
  return L
 L2=subs(it[h:]);L2.sort()
 pw=[x>>VB for x in L2];pv=list(accumulate([x&MASK for x in L2],max))
 a=0
 for x in subs(it[:h]):
  w1=x>>VB
  if w1<=W:
   i=br(pw,W-w1)-1
   if i>=0:
    t=(x&MASK)+pv[i]
    if t>a:a=t
 return a
def DF(aw,av,apw,apv,aW,ab,bud):
 from bisect import bisect_right as br
 m=len(aw);stack=[(0,aW,0,br(apw,aW,0,m+1)-1)];pop=stack.pop;push=stack.append;nodes=0
 while stack:
  i,cap,val,j=pop();nodes+=1
  if nodes>bud:return -1,ab
  if val>ab:ab=val
  if i>=m:continue
  pi=apw[i];bd=val+apv[j]-apv[i]
  if j<m:bd+=(cap-apw[j]+pi)*av[j]//aw[j]
  if bd<=ab:continue
  thr=pi+aw[i]+cap;jj=j
  while jj<m and apw[jj+1]<=thr:jj+=1
  push((i+1,cap,val,jj))
  if aw[i]<=cap:push((i+1,cap-aw[i],val+av[i],j))
 return ab,ab
def B(it,W,cb,vb,cbud=1200,fbud=6000):
 from bisect import bisect_right as br
 from itertools import accumulate as acc
 it.sort(key=lambda x:x[1]/x[0],reverse=True)
 ws=[x[0] for x in it];vs=[x[1] for x in it];n=len(ws);sw=0
 for i in range(1,n):
  j=i
  while j>0 and vs[j]*ws[j-1]>vs[j-1]*ws[j]:
   ws[j],ws[j-1]=ws[j-1],ws[j];vs[j],vs[j-1]=vs[j-1],vs[j];j-=1;sw+=1
  if sw>10*n:
   from fractions import Fraction as Fr
   it.sort(key=lambda x:Fr(x[1],x[0]),reverse=True);ws=[x[0] for x in it];vs=[x[1] for x in it];break
 pw=list(acc(ws,initial=0));pv=list(acc(vs,initial=0))
 b=br(pw,W)-1
 if b>=n:return pv[n]
 cap=W-pw[b];best=pv[b];cap2=W-ws[b];best2=vs[b]
 for i in range(n):
  wi=ws[i]
  if i>b and wi<=cap:cap-=wi;best+=vs[i]
  if i!=b and wi<=cap2:cap2-=wi;best2+=vs[i]
 if best2>best:best=best2
 wb=ws[b];vbk=vs[b];Ln=pv[b]*wb+(W-pw[b])*vbk;thr=(best+1)*wb
 if Ln<thr:return best
 gap=Ln-thr
 core=[i for i,(w,v) in enumerate(zip(ws,vs)) if -gap<=v*wb-vbk*w<=gap];nc=len(core)
 if nc>35 and (cb<=400000 or vb<=400000):return -1
 if nc<=35:
  bv=pv[b];bw=pw[b]
  for i in core:
   if i<b:bv-=vs[i];bw-=ws[i]
  aw=[ws[i] for i in core];av=[vs[i] for i in core]
  apw=list(acc(aw,initial=0));apv=list(acc(av,initial=0));aW=W-bw;ab=best-bv
  cap=aW;gv=0
  for i in range(nc):
   if aw[i]<=cap:cap-=aw[i];gv+=av[i]
  if gv>ab:ab=gv
  r,ab2=DF(aw,av,apw,apv,aW,ab,cbud)
  if r>=0:return bv+r
  best=bv+ab2
 r,_=DF(ws,vs,pw,pv,W,best,fbud)
 return r
def R(it,W):
 bk=[[] for _ in range(W+1)];apps=[b.append for b in bk]
 for w,v in it:apps[w](v)
 out=[]
 for w in range(1,W+1):
  vs=bk[w]
  if vs:vs.sort(reverse=True);out+=[(w,v) for v in vs[:W//w]]
 return out
def S(it,W,V):
 n=len(it)
 if n==1:return it[0][1]
 if W<=5000 and n>4*W:
  it=R(it,W);n=len(it);V=0;sw=0
  for w,v in it:V+=v;sw+=w
  if sw<=W:return V
 cb=(W+1)*(V.bit_length()+1);vb=(V+1)*((2*W+1).bit_length()+1)
 if n<=34:
  if cb<=vb and cb<=200000:return C(it,W,V)
  if vb<cb and vb<=200000:return Vv(it,W,V)
  r=B(it,W,cb,vb,800,2500)
  if r>=0:return r
  r=P(it,W,2500)
  return r if r>=0 else M(it,W)
 if cb<=vb:
  if n*cb<=600000:return C(it,W,V)
 elif n*vb<=600000:return Vv(it,W,V)
 r=B(it,W,cb,vb)
 if r>=0:return r
 if cb<=vb:return C(it,W,V) if cb<=8000000 else P(it,W,100000)
 return Vv(it,W,V) if vb<=8000000 else P(it,W,100000)
for _ in range(nums[0]):
 N=nums[p];W=nums[p+1];p+=2
 if N==0 or W==0:
  p+=2*N;out.append('0');continue
 ws=nums[p:p+2*N:2];vs=nums[p+1:p+2*N:2];p+=2*N
 sw=sum(ws)
 if sw<=W:out.append(str(sum(vs)));continue
 sv=sum(vs);cb=(W+1)*(sv.bit_length()+1)
 if cb<=200000 and N*cb<=600000:
  if cb>30000:
   vb=(sv+1)*((2*W+1).bit_length()+1)
   if vb<cb:out.append(str(Vv(zip(ws,vs),W,sv)));continue
  out.append(str(C(zip(ws,vs),W,sv)));continue
 if max(ws)<=W:out.append(str(S(list(zip(ws,vs)),W,sv)));continue
 it=[(w,v) for w,v in zip(ws,vs) if w<=W and v]
 if it:
  w2,v2=zip(*it);sw=sum(w2);sv=sum(v2)
 else:sw=0;sv=0
 out.append(str(sv) if sw<=W else str(S(it,W,sv)))
fd=os.open(O+'/'+f[:-3]+'.out',os.O_WRONLY|os.O_CREAT|os.O_TRUNC)
os.write(fd,('\n'.join(out)+'\n').encode())
os._exit(0)
