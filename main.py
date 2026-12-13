import os
f=os.listdir('/input')[0]
i=iter(open('/input/'+f).read().split())
n=lambda:int(next(i))
o=[]
for _ in[0]*n():
 r=n();c=n()+2
 g='#'*c+'##'.join(map(next,[i]*r))+'#'*c
 d={g.index('S'):0};q=[*d]
 for p in q:
  for x in(p-1,p+1,p-c,p+c):
   if g[x]!='#'and x not in d:d[x]=d[p]+1;q+=x,
 o+=str(d.get(g.index('E'),-1)),
os.makedirs('/output',exist_ok=1)
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o))
