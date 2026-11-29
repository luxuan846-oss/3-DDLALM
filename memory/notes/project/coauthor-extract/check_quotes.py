import re,sys,pathlib
md,txt=sys.argv[1],sys.argv[2]
def norm(s):
    s=s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('ﬁ','fi').replace('ﬂ','fl').replace('ﬀ','ff')
    s=re.sub(r'-\s*\n\s*','',s); s=re.sub(r'[^A-Za-z0-9]+',' ',s).lower()
    return ' '.join(s.split())
T=norm(pathlib.Path(txt).read_text(errors='ignore'))
bad=tot=0
for line in pathlib.Path(md).read_text().splitlines():
    qs=[]
    if '**引句**' in line:
        q=line.split('**引句**',1)[1].lstrip('：: ').strip().strip('"“”`')
        qs=[x for x in re.split(r'["“”]\s*[…;；/]+\s*["“”]|\s*(?:\.\.\.|…)\s*',q) if len(x)>=20]
    elif re.match(r'\s*[-*\d.]+\s*["“`]',line):
        m=re.findall(r'["“`]([^"”`]{20,})["”`]',line); qs=m[:1]
    for q in qs:
        tot+=1; n=norm(q)
        if n in T: continue
        w=n.split(); hit=any(' '.join(w[i:i+8]) in T for i in range(0,max(1,len(w)-7),4))
        bad+=1; print(('PARTIAL ' if hit else 'MISSING ')+q[:150])
print(f'{md}: {tot} quotes, {bad} not exact')
