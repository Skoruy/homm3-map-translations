import json,sys
k=json.load(open('order.json')); a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,min(b,len(k))): print(f'[{i}] {k[i]!r}')
