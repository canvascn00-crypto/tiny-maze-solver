from glob import*
f=glob('/input/*')[0]
t=open(f).read().split()[1:]
O=open('/output/'+f[7:-2]+'out','w')
while t:
 r=int(t[0])+2;w=len(t[2])+1;g='#'*w+'#'.join(t[2:r])+'#'*w;t=t[r:];D={g.find('S'):0};q=[*D]
 for p in q:
  for n in p-1,p+1,p-w,p+w:
   if g[n]!='#'and n not in D:D[n]=D[p]+1;q+=[n]
 print(D.get(g.find('E'),-1),file=O)