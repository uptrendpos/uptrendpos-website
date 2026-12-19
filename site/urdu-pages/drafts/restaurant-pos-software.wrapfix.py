# .utp-faq-list summary is display:flex: a <bdi> inside splits the question into columns. Wrap the whole question in one <span>.
import re,sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read(); n=0
def w(m):
    global n
    if '<bdi>' not in m[2] or m[2].startswith('<span>'): return m[0]
    n+=1; return m[1]+'<span>'+m[2]+'</span>'+m[3]
s=re.sub(r'(<summary>)(.*?)(</summary>)',w,s,flags=re.S)
open(f,'w',encoding='utf-8').write(s); print('wrapped',n)
