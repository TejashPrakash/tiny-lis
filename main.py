import os,bisect as b
i,op=[os.getenv(f'MAKEFUN_{x}_DIR')for x in('INPUT','OUTPUT')]
f='/'+os.listdir(i)[0]
_,*v=map(int,open(i+f).read().split())
r=[]
while v:
 n,*v=v;t=[]
 for x in v[:n]:j=b.bisect_left(t,x);t[j:j+1]=x,
 v=v[n:];r.append(str(len(t))+'\n')
open(op+f[:-2]+'out','w').write(''.join(r))
