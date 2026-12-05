import json as j,os,re
F=re.compile(r'\w+').findall
M='hapsadtiranxangexclonbor';W='yay hug nap calm vent hype visit game'.split()
I=os.getenv('MAKEFUN_INPUT_DIR');O=os.getenv('MAKEFUN_OUTPUT_DIR')
for f in os.listdir(I):
 d=j.load(open(I+'/'+f));n,m,H,g=d.values();w={x.lower()for x in F(g)if x[2:]};e=[n for n in F(g)if n[0].isupper()and n!='I']
 j.dump({'reply':f"Oh {n}, {W[M.find(m[:3])//3]} again {' '.join(n for h in H if h[0]=='u'and{*map(str.lower,l:=F(h[6:]))}&w for n in l if n[0].isupper()and n!='I')}!",'remember':['met '+' '.join(e[i:i+3])for i in range(0,len(e),3)]},open(O+'/'+f[:-2]+'out','w'))
