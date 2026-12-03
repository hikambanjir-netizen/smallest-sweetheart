import json,os,re,sys
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
M={'happy':'yay','sad':'hug','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
try:
 f=sorted(x for x in os.listdir(I)if x.endswith('.in'))[0]
 c=json.load(open(os.path.join(I,f)));n=f[:-3]
except Exception:
 try:c=json.load(sys.stdin)
 except Exception:c={}
 n='out'
h=c.get('history',[])or[];m=c.get('message','')or''
mw={w.lower() for w in W(m)if len(w)>2}
R=[]
for l in[h[6:]for h in h if h.startswith('user: ')]:
 if any(len(w)>2 and w.lower() in mw for w in W(l)):
  for x in N(l):
   if x not in R:R.append(x)
G=N(m)
if len(G)>10:G=[' '.join(G)]
w=M.get(c.get('mood'),'yay');v=sum(map(ord,m))%3
A=['hey %s, %s, I remember %s.','oh %s, %s, and I remember %s.','hey %s, %s, %s matter to me, love.']
B=['hey %s, %s, tell me more, love.','oh %s, %s, I am here, love.','hey %s, %s, I am here for you, love.']
t=(A[v]%(c.get('name')or'love',w,' and '.join(R)))if R else(B[v]%(c.get('name')or'love',w))
C=[x[11:]for x in h if x.startswith('companion: ')]
if C and[w.lower() for w in W(t)]==[w.lower() for w in W(C[-1])]:t+=' sweetheart'
o=json.dumps({'reply':t,'remember':G},ensure_ascii=False)+'\n'
try:open(os.path.join(O,n+'.out'),'w',encoding='utf-8').write(o)
except Exception:print(o,end='')
