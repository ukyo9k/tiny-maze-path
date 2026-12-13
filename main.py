from glob import*
p,=glob('/input/*')
t=open(p).read().split()[1:]
q=open(f'/output/{p[7:-3]}.out','w').write
while t:
 R,w=map(int,t[:2]);w+=1
 s='#'*w+'#'.join(t[2:R+2])+'#'*w;t=t[R+2:]
 v=f={s.index('S')};e=s.index('E');d=0
 while f and e not in f:
  d+=1;f={i+x for i in f for x in(1,-1,w,-w)if s[i+x]>'#'}-v;v|=f
 q(f'{d*(e in f)or-1}\n')