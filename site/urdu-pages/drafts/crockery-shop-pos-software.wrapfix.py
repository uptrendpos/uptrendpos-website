# flex parents (.utp-fix, .utp-chips a): wrap text + <bdi> in one <span> so the number does not become its own flex column
import re,sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read(); n=0
def w(m):
    global n
    if '<bdi>' not in m[2] or m[2].startswith('<span>'): return m[0]
    n+=1; return m[1]+'<span>'+m[2]+'</span>'+m[3]
s=re.sub(r'(<p class="utp-fix">)(.*?)(</p>)',w,s,flags=re.S)
s=re.sub(r'(<div class="utp-chips[^"]*">)(.*?)(</div>)',lambda m:m[1]+re.sub(r'(<a [^>]*>)(.*?)(</a>)',w,m[2],flags=re.S)+m[3],s,flags=re.S)
open(f,'w',encoding='utf-8').write(s); print('wrapped',n)
