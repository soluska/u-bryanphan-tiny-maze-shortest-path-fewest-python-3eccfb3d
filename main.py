from glob import*
f=glob('/input/*')[0];a=open(f).read().split();i=1;z=''
while i<len(a):
 r,c=map(int,a[i:i+2]);i+=2;g='#'.join(a[i:i+r]);i+=r
 o={j for j,x in enumerate(g)if x!='#'};s={g.index('S')};e=g.index('E');d=0
 while s and e not in s:o-=s;s={p+x for p in s for x in(1,-1,c+1,-c-1)if p+x in o};d+=1
 z+=f'{d*(e in s)or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(z)
