import json,glob,difflib,sys
s=sys.argv[1]
import os
pri=['tyre','furniture','battery','electrical','paint','hardware','auto']
fs=glob.glob('/home/claude/site/urdu-pages/drafts/*.ur.json')
fs.sort(key=lambda f:next((i for i,p in enumerate(pri) if os.path.basename(f).startswith(p)),50),reverse=True)
tm={}
for f in fs:
    d=json.load(open(f))
    for k in('units','attrs'):
        for u in d[k]:
            if u.get('ur'): tm[u['en']]=u['ur']
d=json.load(open(s+'.units.json'))
for k in('units','attrs'):
    for u in d[k]: u['ur']=tm.get(u['en'],'')
json.dump(d,open(s+'.tm.json','w'),ensure_ascii=False,indent=1)
keys=list(tm)
for k in('units','attrs'):
    for u in d[k]:
        if not u['ur']:
            print(u['id'],u.get('tag') or u.get('attr'),'|',u['en'])
            m=difflib.get_close_matches(u['en'],keys,1,0.72)
            if m: print('   ~',m[0] if len(m[0])<250 else '', '=>',tm[m[0]])
print('=====REUSED')
for u in d['units']+d['attrs']:
    if u['ur']: print(u['id'],'|',u['en'][:160],'=>',u['ur'][:160])
