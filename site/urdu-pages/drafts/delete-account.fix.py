# post-apply fixes for delete-account.ur.html: python3 delete-account.fix.py <file>
# 1) phone number alone inside a WhatsApp link renders reversed in RTL -> wrap in <bdi>
# 2) keep the English page's WhatsApp message meaning (deletion request) in Roman Urdu
import re,sys
p=sys.argv[1]; h=open(p,encoding='utf-8').read()
n0=h
h,c1=re.subn(r'(data-track="delete_whatsapp"[^>]*>)(0319 2223292)(</a>)',r'\1<bdi>\2</bdi>\3',h)
def setmsg(track,msg):
    global h
    h,c=re.subn(r'(href="https://wa\.me/923192223292\?text=)[^"]*("[^>]*data-track="%s")'%track,lambda m:m.group(1)+msg+m.group(2),h)
    if c==0:
        h,c=re.subn(r'(data-track="%s"[^>]*href="https://wa\.me/923192223292\?text=)[^"]*(")'%track,lambda m:m.group(1)+msg+m.group(2),h)
    return c
c2=setmsg('delete_toc_whatsapp','Assalam%20o%20Alaikum%2C%20mera%20account%20delete%20karne%20ke%20baray%20mein%20sawal%20hai')
c3=setmsg('delete_whatsapp','Assalam%20o%20Alaikum%2C%20main%20apna%20UpTrendPos%20account%20delete%20karwana%20chahta%20hoon.%20Dukan%20ka%20naam%3A%20%20Registered%20email%20ya%20phone%3A%20')
print('bdi',c1,'toc msg',c2,'msg',c3)
open(p,'w',encoding='utf-8').write(h)
