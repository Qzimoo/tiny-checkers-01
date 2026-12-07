# s5b: s3a with one change: quiet-leaf mobility weight raised from 3 to 5. Hand-written in a ZCode session; candidate for tiny-checkers-01 submission #5; most wins and most clock margin in A/B.
import json,os,urllib.request as H
NA=(1<<64)-1^0x0101010101010101
NH=(1<<64)-1^0x8080808080808080
D=0xAA55AA55AA55AA55
Q=[[0]*64,[0]*64]
for s in range(64):
 r,f=divmod(s,8)
 Q[0][s]=99+(f%7>0)+(0,0,2,4,7,11,16,0)[r]+(8,4,4,8)[f>>1]*(r<1)+(3 if 1<r<6 and 1<f<6 else 0)
 Q[1][s]=150+3*(min(f,7-f)+min(r,7-r))
S=[chr(97+f)+str(r+1)for r in range(8)for f in range(8)]
X=Exception
N=U=B=G=n=LIM=0
CAP=60000;TOT=40_000_000
TT={}
def jmp(i,k,f,T,E,c,p,o):
 b=1<<i;x=(b<<9&NA|b<<7&NH|(b>>9&NH|b>>7&NA if k else 0))&T;e=0
 while x:
  y=x&-x;x^=y;l=2*y.bit_length()-2-i
  if l>=0 and E>>l&1:
   e=1
   if k<1 and l>55:o.append((f,l,c|y,1,p+[l]))
   else:jmp(l,k,f,T^y,E|y|b,c|y,p+[l],o)
 if e<1 and c:o.append((f,i,c,0,p))
def gen(M,K,T,E,L):
 A=M|K;o=[]
 if L:
  J=A&(T<<9&NA|T<<7&NH|T>>9&NH|T>>7&NA)
  while J:
   t=J&-J;J^=t;i=t.bit_length()-1
   jmp(i,K>>i&1,i,T,E|t,0,[i],o)
  return o
 x=(A<<9&NA|A<<7&NH)&E
 while x:
  t=x&-x;x^=t;j=t.bit_length()-1
  for i in(j-9,j-7):
   if A>>i&1:o.append((i,j,0,j>55 and K>>i&1<1,None))
 x=(K>>9&NH|K>>7&NA)&E
 while x:
  t=x&-x;x^=t;j=t.bit_length()-1
  for i in(j+9,j+7):
   if K>>i&1:o.append((i,j,0,0,None))
 return o
def mb(a,k,E):return((a<<9&NA|a<<7&NH|k>>9&NH|k>>7&NA)&E).bit_count()
def lc(A,K,T,E):
 return((A<<9&NA)&T)<<9&NA&E|((A<<7&NH)&T)<<7&NH&E|((K>>9&NH)&T)>>9&NH&E|((K>>7&NA)&T)>>7&NA&E
def ab(M,K,tM,tK,uM,uK,vM,vK,s,q,d,al,be):
 global N
 N+=1
 if N>LIM:raise X
 if q>39:return 0
 A=M|K;T=tM|tK;E=D&~(A|T);L=lc(A,K,T,E)
 if L<1 and d<1:
  if(A<<9&NA|A<<7&NH|K>>9&NH|K>>7&NA)&E<1:return-999999-d
  return s+s*(24-(A|T).bit_count())//96+5*(mb(A,K,E)-mb(vM|vK,vK,D&~(uM|uK|vM|vK)))
 o=gen(M,K,T,E,L)
 if not o:return-999999-d
 key=(M,K,tM,tK);t=TT.get(key,0)
 if t:o[0],o[t]=o[t],o[0]
 b=-10**9;bi=0
 for e,(i,j,c,w,_)in enumerate(o):
  I=1<<i;J=1<<j;y=K>>i&1;I2=1<<(i^63);J2=1<<(j^63)
  if y:a,a2,a3,a4=M,K^I|J,uM,uK^I2|J2
  else:a,a2,a3,a4=M^I|J,K,uM^I2|J2,uK
  if w:a^=J;a2|=J;a3^=J2;a4|=J2
  s2=s-Q[y][i]+Q[y or w][j];c2=0;x=c
  while x:
   z=x&-x;x^=z;z=z.bit_length()-1
   s2+=Q[tK>>z&1][z^63];c2|=1<<(z^63)
  v=-ab(vM&~c2,vK&~c2,a3,a4,tM&~c,tK&~c,a,a2,-s2,q+1 if c<1 else 0,d-1,-be,-al)
  if v>b:b=v;bi=e
  if v>al:
   al=v
   if al>=be:break
 TT[key]=t if bi<1 else 0 if bi==t else bi
 return b
def think(M,K,tM,tK,uM,uK,vM,vK,q):
 global N,U,B
 TT.clear();N=0
 A=M|K;T=tM|tK;E=D&~(A|T)
 o=gen(M,K,T,E,lc(A,K,T,E))
 if o[1:]:
  s=0
  for p,k,g in((M,0,1),(K,1,1),(tM,0,-1),(tK,1,-1)):
   while p:
    z=p&-p;p^=z;s+=g*Q[k][(z.bit_length()-1)^(63 if g<0 else 0)]
  key=(M,K,tM,tK);TT[key]=0;r=0
  try:
   for d in range(1,64):ab(M,K,tM,tK,uM,uK,vM,vK,s,q,d,-10**9,10**9);r=TT[key]
  except X:pass
  o=o[r]
 else:o=o[0]
 U+=N;B-=N
 return o
def choose(g):
 global LIM
 L=g["legal_moves"]
 try:
  LIM=min(CAP,max(200,B//max(6,64-n)))
  p=g["position"].split();P=[0]*4;R=[0]*4
  for i,ch in enumerate(p[0]):
   if ch!=".":
    c=".bBwW".index(ch)-1;r=i>>2;s=8*r+2*(i&3)+(r&1)
    P[c]|=1<<s;R[c]|=1<<(s^63)
  w=p[1]=="w";o=2*w;a,b=(R,P)if w else(P,R)
  m=think(a[o],a[o+1],a[2-o],a[3-o],b[o],b[o+1],b[2-o],b[3-o],int(p[2]))
  t="".join(S[s^63*w]for s in(m[4]or m[:2]))
  if t not in L:raise X
  return t
 except Exception:return L[0]
def post(a,b):return json.load(H.urlopen(H.Request(os.environ["MAKEFUN_ENV_URL"]+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"}),timeout=30))
if __name__=="__main__":
 g=None
 while 1:
  try:
   if not g or g["status"]!="your_move":g=post("/game",{})
   else:
    L=g["legal_moves"];m=L[0]
    if g["game"]!=G:G=g["game"];n=0;B=(TOT-U)//(g["games"]-G+1)
    if g["clock_left_ms"]>44999 and L[1:]:n+=1;m=choose(g)
    g=post("/move",{"game":G,"move":m})
   if g["status"]=="done":break
  except Exception:g=None
