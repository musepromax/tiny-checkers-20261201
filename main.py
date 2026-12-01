import json,os,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
S=[];J=[]
for i in range(32):
 q,c=i//4,i%4*2+(i//4)%2;s=[];j=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=q+a,c+b;s+=[x*4+y//2 if 0<=x<8 and 0<=y<8 else -1]
  x,y=q+2*a,c+2*b;j+=[x*4+y//2 if 0<=x<8 and 0<=y<8 else -1]
 S+=[s];J+=[j]
AD=[0,1,3,5,8,12,17,24]
TT={};N=[0]
class A(Exception):pass
def B(m):
 while m:
  l=m&-m;yield l.bit_length()-1;m^=l
def ck():
 N[0]+=1
 if N[0]>30000:raise A
def nm(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def ps(p):
 b=[0,0,0,0]
 for i,c in enumerate(p.split()[0]):
  if c!='.':b['bBwW'.index(c)]|=1<<i
 return b
def ev(a):
 bm,bk,wm,wk=a;s=0
 for i in B(bm):s+=100+AD[i//4]+(6 if i<4 else 0)
 for i in B(bk):s+=175+(5 if i in(13,14,17,18)else 0)
 for i in B(wm):s-=100+AD[7-i//4]+(6 if i>=28 else 0)
 for i in B(wk):s-=175+(5 if i in(13,14,17,18)else 0)
 n=(bm|bk|wm|wk).bit_count()
 return s+s*(12-n)//12 if n<12 else s
def df(i,k,ow,fo,pa,cp,ou,t):
 f=0
 for d in range(4):
  if not k and d//2!=t:continue
  m=S[i][d];l=J[i][d]
  if m>=0 and l>=0 and fo>>m&1 and not ow>>l&1 and not fo>>l&1:
   f=1
   if not k and l//4==7-7*t:ou.append((pa+(l,),cp|1<<m,1))
   else:df(l,k,ow^1<<i|1<<l,fo^1<<m,pa+(l,),cp|1<<m,ou,t)
 if not f and len(pa)>1:ou.append((pa,cp,0))
def gn(a,t,c=0):
 om,ok,em,ek=a[2*t:]+a[:2*t]
 ow=om|ok;fo=em|ek;cp=[]
 for i in B(ow):df(i,(ok>>i)&1,ow,fo,(i,),0,cp,t)
 if cp or c:return cp
 q=[]
 for i in B(ow):
  k=(ok>>i)&1
  for d in range(4):
   if not k and d//2!=t:continue
   l=S[i][d]
   if l>=0 and not ow>>l&1 and not fo>>l&1:q.append(((i,l),0,1 if not k and l//4==7-7*t else 0))
 return q
def ap(a,t,m):
 b=list(a);pa,cp,cr=m;f=pa[0];l=pa[-1];x=2*t;y=2-x
 b[y]&=~cp;b[y+1]&=~cp
 if b[x+1]>>f&1:b[x+1]^=1<<f|1<<l
 elif cr:b[x]^=1<<f;b[x+1]|=1<<l
 else:b[x]^=1<<f|1<<l
 return tuple(b)
def qs(a,t,al,be,qd,pl):
 ck()
 s=ev(a)
 if t:s=-s
 if s>=be:return be
 if s>al:al=s
 if qd<=0:return al
 for m in gn(a,t,1):
  v=-qs(ap(a,t,m),t^1,-be,-al,qd-1,pl+1)
  if v>=be:return be
  if v>al:al=v
 return al
def ng(a,t,d,al,be,pl):
 ck()
 k=a+(t,);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 mv=gn(a,t)
 if not mv:return -99999+pl
 if d<=0:return qs(a,t,al,be,8,pl)
 mv.sort(key=lambda m:(-m[1].bit_count(),not m[2]))
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 a0=al;b=-999999;bm=None
 for j,m in enumerate(mv):
  c=ap(a,t,m)
  v=-ng(c,t^1,d-1,-al-1,-al,pl+1)if j else -ng(c,t^1,d-1,-be,-al,pl+1)
  if j and al<v<be:v=-ng(c,t^1,d-1,-be,-v,pl+1)
  if v>b:b=v;bm=m
  if v>al:al=v
  if al>=be:break
 if len(TT)>400000:TT.clear()
 TT[k]=(d,b,1 if al>=be else 0 if b>a0 else 2,bm)
 return b
def bt(a,t):
 mv=gn(a,t)
 if len(mv)==1:return mv[0]
 N[0]=0;bm=mv[0]
 for d in(2,4,6,8,10,12):
  try:
   mv.sort(key=lambda m:(-m[1].bit_count(),not m[2]))
   al=-999999;cu=None
   for j,m in enumerate(mv):
    c=ap(a,t,m)
    v=-ng(c,t^1,d-1,-al-1,-al,1)if j else -ng(c,t^1,d-1,-999999,-al,1)
    if j and al<v:v=-ng(c,t^1,d-1,-999999,-v,1)
    if v>al:al=v;cu=m
   bm=cu
  except A:break
 return bm
def po(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(q)as z:return json.load(z),z.status
 except Exception:return None,0
def pl(g):
 a=ps(g['position']);t=0 if g['colour']=='black' else 1;m=bt(a,t)
 if not m:return g['legal_moves'][0]
 s=''.join(nm(i)for i in m[0])
 return s if s in g['legal_moves']else g['legal_moves'][0]
bd=0;fl=0
while 1:
 g,s=po('/game',{})
 if s!=200 or not g:
  fl+=1
  if fl>20:break
  continue
 fl=0
 if g.get('status')=='done':break
 bd=0
 while g.get('status')=='your_move':
  h,s=po('/move',{'game':g['game'],'move':pl(g)})
  if s==200:bd=0;g=h
  else:
   bd+=1
   if bd>1:po('/resign',{'game':g['game']});break
   g,_=po('/game',{})
   if not g or g.get('status')!='your_move':break
 print(g.get('game'),g.get('outcome'))
