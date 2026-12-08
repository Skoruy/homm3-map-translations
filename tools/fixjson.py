import re,sys,json
for f in sys.argv[1:]:
    out=[]
    for line in open(f,encoding='utf-8').read().split('\n'):
        m=re.match(r'^("\d+": ")(.*)("(,?))$',line)
        if m:
            body=re.sub(r'(?<!\\)"', '\\"', m.group(2))
            line=m.group(1)+body+m.group(3)
        out.append(line)
    s='\n'.join(out); json.loads(s); open(f,'w',encoding='utf-8').write(s); print('ok',f)
