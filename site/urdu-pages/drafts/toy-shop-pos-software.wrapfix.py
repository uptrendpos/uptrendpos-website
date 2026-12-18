# run after paint-store wrapfix: the age list "0-2, 3-5, 6-8" needs direction:rtl so it reads right to left with the rest (site CSS forces bdi ltr)
import re,sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
s,n=re.subn(r'<bdi>(\d+-\d+,[\d, -]*)</bdi>',r'<bdi style="direction:rtl">\1</bdi>',s)
open(f,'w',encoding='utf-8').write(s); print('comma fixed',n)
