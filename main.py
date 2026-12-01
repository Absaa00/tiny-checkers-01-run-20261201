import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','')
NB=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);a=[]
 for df,dr in ((-1,-1),(1,-1),(-1,1),(1,1)):
  g=f+df;s=r+dr
  if 0<=g<8 and 0<=s<8:
   j=s*4+(g-(s&1))//2;h=f+2*df;t=r+2*dr;l=-1
   if 0<=h<8 and 0<=t<8:l=t*4+(h-(t&1))//2
   a.append((j,l))
 NB.append(a)
PB=[6*(i//4) for i in range(32)]
PW=[6*(7-i//4) for i in range(32)]
KB=[2 if 2<=i//4<=5 and 2<=2*(i%4)+(i//4&1)<=5 else 0 for i in range(32)]
E={98:(119,87),119:(98,66)}
O={98:119,119:98}
def nm(i):return chr(97+2*(i%4)+(i//4&1))+str(i//4+1)
def ni(s):
 f=ord(s[0])-97;r=int(s[1])-1;return r*4+(f-(r&1))//2
def caps(b,sd,i,p,out):
 q=b[i];K=q<90
 for j,l in NB[i]:
  if l>=0 and b[l]==46 and b[j] in E[sd] and (K or (sd==98 and l//4>i//4) or (sd==119 and l//4<i//4)):
   n=bytearray(b);n[l]=q;n[i]=46;n[j]=46;r=l//4
   if not K and ((sd==98 and r==7) or (sd==119 and r==0)):
    n[l]=q-32;out.append(p+(l,));continue
   m=len(out);caps(bytes(n),sd,l,p+(l,),out)
   if len(out)==m:out.append(p+(l,))
def gen(b,sd):
 out=[]
 for i,q in enumerate(b):
  if q in E[O[sd]]:caps(b,sd,i,(i,),out)
 if out:return out
 for i,q in enumerate(b):
  if q in E[O[sd]]:
   K=q<90
   for j,l in NB[i]:
    if b[j]==46 and (K or (sd==98 and j//4>i//4) or (sd==119 and j//4<i//4)):out.append((i,j))
 return out
def apply(b,m,sd):
 n=bytearray(b);q=n[m[0]];n[m[0]]=46
 for a,z in zip(m,m[1:]):
  if abs(z//4-a//4)==2:
   fa=2*(a%4)+(a//4&1);fz=2*(z%4)+(z//4&1);fm=(fa+fz)//2;rm=(a//4+z//4)//2;n[rm*4+(fm-(rm&1))//2]=46
 n[m[-1]]=q
 if q>90 and ((sd==98 and m[-1]//4==7) or (sd==119 and m[-1]//4==0)):n[m[-1]]=q-32
 return bytes(n)
def ev(b,sd):
 s=0
 for i,q in enumerate(b):
  if q==98:s+=100+PB[i]
  elif q==66:s+=160+KB[i]
  elif q==119:s-=100+PW[i]
  elif q==87:s-=160+KB[i]
 return s if sd==98 else -s
T={};N=[0];BUD=12000
class A(Exception):pass
def srch(b,sd,d,a,be):
 N[0]+=1
 if N[0]>BUD:raise A
 k=(b,sd,d)
 if k in T:return T[k]
 mv=gen(b,sd)
 if not mv:return -10000
 if d<=0:
  if d<=-10:
   v=ev(b,sd);T[k]=v;return v
  cp=[m for m in mv if len(m)>2]
  if not cp:
   v=ev(b,sd);T[k]=v;return v
  mv=cp;d-=1
 else:mv.sort(key=lambda m:-len(m))
 v=-10**9
 for m in mv:
  s=-srch(apply(b,m,sd),O[sd],d-1,-be,-a)
  if s>v:v=s
  if v>a:a=v
  if a>=be:break
 T[k]=v;return v
def root(b,sd,ms):
 if len(ms)==1:return ms[0]
 if len(T)>300000:T.clear()
 ms.sort(key=lambda m:-len(m));bm=ms[0];N[0]=0
 for d in range(1,13):
  try:
   a=-10**9;be=10**9;cur=None
   for m in ms:
    s=-srch(apply(b,m,sd),O[sd],d-1,-be,-a)
    if s>a:a=s;cur=m
   bm=cur
  except A:break
 return bm
def post(p,o):
 r=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(r))
def main():
 while True:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   pos=g['position'].split();b=pos[0].encode();sd=98 if pos[1]=='b' else 119
   lg=g.get('legal_moves') or []
   if lg:ms=[tuple(ni(s[i:i+2]) for i in range(0,len(s),2)) for s in lg]
   else:ms=gen(b,sd)
   try:m=root(b,sd,ms)
   except Exception:m=ms[0]
   mv=''.join(nm(i) for i in m)
   try:g=post('/move',{'game':g['game'],'move':mv})
   except Exception:g=post('/game',{})
if __name__=='__main__':main()
