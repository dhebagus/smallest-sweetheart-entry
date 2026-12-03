import json,os,re
F=re.compile(r'\w+').findall
M={'hap':'yay','sad':'hug','tir':'nap','anx':'calm','ang':'vent','exc':'hype','lon':'visit','bor':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
def N(L):return[n for n in L if n[0].isupper()and n!='I']
for f in os.listdir(I):
 if'.in'in f:
  d=json.load(open(I+'/'+f));g=d['message'];w={x.lower()for x in F(g)if x[2:]};r=[]
  for h in d['history']:
   if h[0]=='u':
    L=F(h[6:])
    if any(x[2:]and x.lower()in w for x in L):r+=[n for n in N(L)if n not in r]
  e=N(F(g));p=f"Oh {d['name']}, {M[d['mood'][:3]]} again {' '.join(r)}!"
  json.dump({'reply':p,'remember':['met '+' '.join(e[i:i+3])for i in range(len(e))[::3]]},open(O+'/'+f[:-3]+'.out','w'))
