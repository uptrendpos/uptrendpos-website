# number-only .utp-ct-val values get no <bdi> from ur_tool apply and show reversed in RTL ("2223292 0319"): wrap them
import sys
f=sys.argv[1]; s=open(f,encoding='utf-8').read()
s=s.replace('<span class="utp-ct-val">0319 2223292</span>','<span class="utp-ct-val"><bdi>0319 2223292</bdi></span>')
s=s.replace('<span class="utp-ct-val">+92 319 2223292<br>+92 315 1777384</span>','<span class="utp-ct-val"><bdi>+92 319 2223292</bdi><br><bdi>+92 315 1777384</bdi></span>')
open(f,'w',encoding='utf-8').write(s)
