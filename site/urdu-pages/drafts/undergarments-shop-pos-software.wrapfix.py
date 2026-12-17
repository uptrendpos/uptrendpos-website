# run after paint-store wrapfix: site CSS sets bdi{direction:ltr}, so "3," shows its comma on the wrong (right) side; direction:rtl on that one <bdi> puts it after the number
import re,sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
s,n=re.subn(r'<bdi>([\d,]*\d,)</bdi>',r'<bdi style="direction:rtl">\1</bdi>',s)
open(f,'w',encoding='utf-8').write(s); print('comma fixed',n)
