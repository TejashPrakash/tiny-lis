import os,bisect
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
t,*a=map(int,open(I+'/'+f,'rb').read().split())
o=b''
while a:
 n,*a=a;d=[]
 for x in a[:n]:j=bisect.bisect_left(d,x);d[j:j+1]=x,
 a=a[n:];o+=b'%d\n'%len(d)
open(O+'/'+f[:-3]+'.out','wb').write(o)
