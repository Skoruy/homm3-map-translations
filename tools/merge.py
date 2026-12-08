import json,sys,os
db_path=os.environ.get('DB','strings.ru.json'); k=json.load(open('order.json'))
db=json.load(open(db_path)) if os.path.exists(db_path) else {x:'' for x in k}
for x in k: db.setdefault(x,'')
for f in sys.argv[1:]:
    for i,v in json.load(open(f,encoding='utf-8')).items(): db[k[int(i)]]=v
json.dump(db,open(db_path+'.tmp','w',encoding='utf-8'),ensure_ascii=False,indent=1); os.replace(db_path+'.tmp',db_path)
print(db_path,'untranslated:',sum(1 for v in db.values() if not v))
