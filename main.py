import os,bisect as b
I,O=[os.getenv(f'MAKEFUN_{x}_DIR')for x in('INPUT','OUTPUT')]
f='/'+os.listdir(I)[0]
_,*a=map(int,open(I+f).read().split())
r=[]
while a:
 n,*a=a;d=[]
 for x in a[:n]:j=b.bisect_left(d,x);d[j:j+1]=x,
 a=a[n:];r.append(str(len(d)))
open(O+f[:-2]+'out','w').write('\n'.join(r)+'\n' if r else '')