# run after paint-store wrapfix: the rug size list "4x6, 5x8" must read right to left. direction:rtl alone is not enough
# (the x makes it one left-to-right run), so a right-to-left mark (&rlm;) goes after the comma as well.
import re,sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
s,n=re.subn(r'<bdi[^>]*>(\d+x\d+), (\d+x\d+)</bdi>',r'<bdi style="direction:rtl">\1, &rlm;\2</bdi>',s)
open(f,'w',encoding='utf-8').write(s); print('fixed',n)
