from bisect import*
from glob import*
f,=glob('/input/*')
w=open('/output/'+f[7:-2]+'out','w')
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):i=bisect(d,x-1);d[i:i+1]=[x]
 print(len(d),file=w)