import os,bisect,time
t0=time.perf_counter()
f=os.listdir('/input')[0]
t,*a=map(int,open('/input/'+f,'rb').read().split())
o=[];p=0;bl=bisect.bisect_left
for _ in[0]*t:
    n=a[p];p+=1;d=[]
    for x in a[p:p+n]:
        j=bl(d,x)
        if j==len(d):d.append(x)
        else:d[j]=x
    o.append(str(len(d)));p+=n
open('/output/'+f[:-3]+'.out','wb').write('\n'.join(o).encode())
t1=time.perf_counter()
print(f'Time: {t1-t0:.4f}s',file=open('/dev/stderr','w'))