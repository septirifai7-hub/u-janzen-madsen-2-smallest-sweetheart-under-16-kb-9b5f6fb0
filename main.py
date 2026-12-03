import json,re,glob,sys
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
a='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
M=dict(zip(a[::2],a[1::2]))
P=[(f,'/output/'+f.split('/')[-1][:-3]+'.out')for f in glob.glob('/input/*.in')]or[(sys.argv[1],sys.argv[2])]
for s,t in P:
 d=json.load(open(s,'rb'));m={w.lower()for w in W(d['message'])if len(w)>2};R=[];L=[]
 for l in d['history']:
  if l[:6]=='user: ':
   if m&{w.lower()for w in W(l[6:])if len(w)>2}:
    for w in N(l[6:]):
     if w not in R:R+=[w]
  elif l[:10]=='companion:':L=[w.lower()for w in W(l[11:])]
 r=M[d['mood']]+', '+d['name']+(', '+', '.join(R)if R else '')+'!'
 if[w.lower()for w in W(r)]==L:r=r[:-1]+' again!'
 n=N(d['message'])
 open(t,'wb').write(json.dumps({'reply':r,'remember':[' '.join(n)]if n else[]}).encode()+b'\n')
