import os,bisect
I,O=[os.getenv('MAKEFUN_'+x+'_DIR')or'/'+x.lower()for x in('INPUT','OUTPUT')]
f=os.listdir(I)[0]
_,*a=map(int,open(I+'/'+f).read().split())
o=''
while a:
 n,*a=a;d=[]
 for x in a[:n]:j=bisect.bisect_left(d,x);d[j:j+1]=x,
 a=a[n:];o+=f'{len(d)}\n'
open(O+'/'+f[:-2]+'out','w').write(o)