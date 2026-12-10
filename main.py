import os,bisect as b
I,O=[os.getenv(f'MAKEFUN_{x}_DIR')for x in('INPUT','OUTPUT')]
f='/'+os.listdir(I)[0]
o=open(O+f[:-2]+'out','w')
_,*a=map(int,open(I+f).read().split())
while a:
 n,*a=a;d=[]
 for x in a[:n]:j=b.bisect_left(d,x);d[j:j+1]=x,
 a=a[n:];print(len(d),file=o)