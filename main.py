import os
E=os.getenv
d=E('MAKEFUN_INPUT_DIR','/input')
o=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(d)[0]
l=open(d+'/'+f).read().split()
p=1;R=[]
while p<len(l):
 r,c=map(int,l[p:p+2]);p+=2
 g='#'.join(l[p:p+r]);p+=r;w=c+1
 s={g.index('S')};e=g.index('E');v=s;n=0
 while s and e not in v:
  n+=1;s={y for x in s for y in(x-1,x+1,x-w,x+w)if 0<=y<len(g)and g[y]!='#'}-v;v|=s
 R+=[str(n)if e in v else'-1']
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(R))
