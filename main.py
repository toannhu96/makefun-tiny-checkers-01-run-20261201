import json,os,urllib.request as R,urllib.error as Z
U=os.environ["MAKEFUN_ENV_URL"]
P=((1,2),(3,4));F=((8,10),(-8,-10));C=(9,2);D=(8,10,-8,-10);CAP=8000
SQ=[((k//4)+2)*9+(k%4)*2+(k//4)%2 for k in range(32)]
V={p:[0]*108 for p in(0,9,1,2,3,4)}
for i in SQ:
    r=i//9-2;f=i%9;c=min(f,7-f)+min(r,7-r)
    V[1][i]=100+4*r+2*c+6*(r<1);V[3][i]=-(100+4*(7-r)+2*c+6*(r>6))
    V[2][i]=160+3*c;V[4][i]=-V[2][i]
T={};H={}
class Q(Exception):0
def J(b,i,p,s,t,o):
    f=0
    for d in D if p%2<1 else F[s]:
        m=i+d;l=m+d
        if b[m]in P[1-s]and b[l]==0:
            f=1;q=b[m];b[m]=0
            if p&1 and l//9==C[s]:
                c=bytearray(b);c[l]=p+1;o.append((c,t+[l]))
            else:J(b,l,p,s,t+[l],o)
            b[m]=q
    if not f and t[1:]:
        c=bytearray(b);c[i]=p;o.append((c,t))
def G(b,s):
    o=[];L=[i for i in SQ if b[i]in P[s]]
    for i in L:
        p=b[i];b[i]=0;J(b,i,p,s,[i],o);b[i]=p
    if o:return o
    for i in L:
        p=b[i]
        for d in D if p%2<1 else F[s]:
            l=i+d
            if b[l]==0:
                c=bytearray(b);c[i]=0;c[l]=p+1 if p&1 and l//9==C[s]else p;o.append((c,[i,l]))
    return o
def E(b,s):
    e=sum(V[b[i]][i]for i in SQ);n=32-b.count(0)
    return e*(48-n)//24*(1-2*s)
def S(b,s,d,a,B,y,n):
    global N
    N+=1
    if N>CAP and X:raise Q
    if n>39:return 0
    ms=G(b,s)
    if not ms:return y-9000
    if d<1 and abs(ms[0][1][1]-ms[0][1][0])<11:return E(b,s)
    k=(bytes(b),s,n*(n>29));e=T.get(k);tm=0
    if e:
        tm=e[3]
        if e[0]>=d:
            v=e[2];f=e[1]
            if f<1 or f==1 and v>=B or f>1 and v<=a:return v
    ms.sort(key=lambda m:-H.get((m[1][0],m[1][-1]),0)-(m[1]==tm)*10**9)
    a0=a;z=-99999;bm=0
    for c,t in ms:
        v=-S(c,1-s,d-1,-B,-a,y+1,(n+1)*(abs(t[1]-t[0])<11))
        if v>z:z=v;bm=t
        if v>a:a=v
        if a>=B:
            H[(t[0],t[-1])]=H.get((t[0],t[-1]),0)+d*d;break
    T[k]=(d,2 if z<=a0 else 1 if z>=B else 0,z,bm)
    return z
def go(g):
    global N,X
    z,s,n=g["position"].split();s=s=="w";n=int(n);b=bytearray([9])*108
    for k,h in enumerate(z):b[SQ[k]]=".bBwW".find(h)
    lg=g["legal_moves"]
    if len(lg)<2:return lg[0]
    ms=G(b,s);T.clear();H.clear();N=0;best=ms[0][1]
    for d in range(1,40):
        X=d>1;a=-99999;cur=best
        try:
            for c,t in ms:
                v=-S(c,1-s,d-1,-99999,-a,1,(n+1)*(abs(t[1]-t[0])<11))
                if v>a:a=v;cur=t
        except Q:break
        best=cur;ms.sort(key=lambda m:m[1]!=best)
        if abs(a)>8000:break
    m="".join("abcdefgh"[i%9]+str(i//9-1)for i in best)
    return m if m in lg else lg[0]
def post(p,**k):
    r=R.Request(U+p,json.dumps(k).encode(),{"content-type":"application/json"})
    return json.load(R.urlopen(r))
while 1:
    g=post("/game")
    if g["status"]=="done":break
    while g["status"]=="your_move":
        try:g=post("/move",game=g["game"],move=go(g))
        except Z.HTTPError:g=post("/move",game=g["game"],move=g["legal_moves"][0])
