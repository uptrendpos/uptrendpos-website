import cv2,numpy as np
K=4
def poly(shape,pts,blur=0,soft=0):
    m=np.zeros(shape[:2],np.uint8);cv2.fillPoly(m,[np.round(np.array(pts)*16).astype(np.int32)],255,cv2.LINE_AA,4)
    return cv2.GaussianBlur(m,(0,0),blur) if blur else m
def over(base,top,m):
    a=m[:,:,None].astype(np.float32)/255;return (base*(1-a)+top*a).astype(np.uint8)
# ---------- printer
im=cv2.imread('24536b61_4x.png');m=cv2.imread('24536b61_m.png',0)
# body outline (drops papers behind)
out=[(282,880),(300,820),(322,783),(338,775),(1100,798),(1150,801),(1168,815),(1194,890),(1199,960),(1250,1330),(1256,1360),(1281,1620),(1280,1665),(1252,1858),(1242,1895),(1190,2062),(222,2030),(168,1890),(160,1858),(133,1660),(131,1610),(150,1500),(186,1318),(250,985)]
X0,Yp,Yb=100,60,2110
O=poly((2560*K,1440*K),np.array(out)*K)
M=cv2.resize(m,(1440*K,2560*K),interpolation=cv2.INTER_CUBIC);M=np.clip((M.astype(np.float32)-100)*2.6,0,255).astype(np.uint8)
O2=cv2.dilate(O,np.ones((13,13),np.uint8))
M=np.minimum(M,O2);M=np.maximum(M,cv2.erode(O,np.ones((25,25),np.uint8)));M=cv2.resize(cv2.GaussianBlur(cv2.resize(M,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),4),(M.shape[1],M.shape[0]),interpolation=cv2.INTER_CUBIC);M=np.clip((M.astype(np.float32)-165)*7,0,255).astype(np.uint8);M=cv2.GaussianBlur(M,(0,0),1.5)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
grn=np.zeros(im.shape[:2],np.uint8);grn[910*K:965*K,290*K:395*K]=255;grn=np.minimum(grn,np.clip((hsv[:,:,1].astype(np.int32)-90)*4,0,255).astype(np.uint8));grn[hsv[:,:,2]<70]=0;grn=cv2.GaussianBlur(grn,(0,0),6)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
# remove dust specks on plain black faces
plain=poly(im.shape,np.array([(440,830),(1120,845),(1205,1300),(445,1255)])*K)
plain=np.maximum(plain,poly(im.shape,np.array([(172,1545),(372,1540),(400,1450),(1130,1460),(1215,1420),(1235,1640),(1190,1690),(190,1670),(165,1640)])*K))
sm=cv2.medianBlur(cv2.resize(g,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.uint8),31);sm=cv2.GaussianBlur(sm,(0,0),8).astype(np.float32)
q=(cv2.resize(plain,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_AREA)>250)
q1=q.copy();q1[1420:]=False;q2=q.copy();q2[:1420]=False
for qq in (q1,q2):
    w=qq.astype(np.float32);bl=cv2.GaussianBlur(sm*w,(0,0),110)/np.maximum(cv2.GaussianBlur(w,(0,0),110),1e-3);sm=np.where(qq,bl*.85+sm*.15,sm)
sm=cv2.GaussianBlur(sm,(0,0),3)
sm=cv2.resize(sm,(g.shape[1],g.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)
hi=g-sm;pm=cv2.GaussianBlur(plain,(0,0),12).astype(np.float32)/255
rng=np.random.default_rng(1);nz=cv2.GaussianBlur(rng.normal(0,1,(g.shape[0]//2,g.shape[1]//2)).astype(np.float32),(0,0),1.1);nz=cv2.resize(nz,(g.shape[1],g.shape[0]))*7
g=g*(1-pm)+(sm+np.clip(hi,-4,4)*.5+nz)*pm
# printer brand removed
br=poly(im.shape,np.array([(480,1735),(935,1745),(935,1845),(480,1835)])*K,blur=14).astype(np.float32)/255
g=g*(1-br)+(sm*0+np.median(g[1850*K:1862*K,520*K:900*K])+nz*.6)*br
g=np.clip(g/255,0,1)**.95;g=np.clip(g*1.05+.008,0,1)*255
n=np.dstack([g*1.03,g,g*.97]).clip(0,255).astype(np.uint8);im=over(n,im,grn)
rgba=np.dstack([im,M])
# paper
pw=cv2.imread('receipt2.png').astype(np.float32);ph,pwid=pw.shape[:2]
LEN=880;W2=592
H,Wd=im.shape[:2];ys,xs=np.mgrid[(1375-LEN-60)*K//2:1385*K//2,300*K//2:1300*K//2].astype(np.float32)
ys=ys*2/K;xs=xs*2/K
v=np.clip((1366-ys)/LEN,-.05,1.1)
for _ in range(3):
    cx=770+26*v**2;wd=W2*(1+.05*v);u=(xs-cx)/wd+.5
    v=(1360+(u-.5)*17*(1-v)+10*np.sin(np.pi*u)*v-ys)/LEN
cx=770+26*v**2;wd=W2*(1+.05*v);u=(xs-cx)/wd+.5
teeth=.006*np.abs(((u*70)%1)*2-1)
mk=np.clip(np.minimum(np.minimum(u,1-u)*wd*K/2,np.minimum(v+.004,1-teeth-v)*LEN*K/2)+.5,0,1)
p=cv2.remap(cv2.GaussianBlur(pw,(0,0),.9),u*pwid,(1-v)*ph,cv2.INTER_AREA if False else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
shade=1-.30*np.exp(-np.clip(v,0,1)/.035)-.07*np.clip(u-.55,0,1)*2-.05*np.clip(v-.8,0,1)*5+.0
p=np.clip(p*shade[:,:,None]*np.array([1.0,.995,.985]),0,255)
up=lambda a:cv2.resize(a,(a.shape[1]*2,a.shape[0]*2),interpolation=cv2.INTER_CUBIC)
p=up(p.astype(np.uint8));mk=up((mk*255).astype(np.uint8))
y0=((1375-LEN-60)*K//2)*2;x0=(300*K//2)*2;hh,ww=mk.shape
# shadow on printer
S=np.zeros((H,Wd),np.uint8);S[y0:y0+hh,x0:x0+ww]=mk;S=cv2.warpAffine(S,np.float32([[1,0,40*K/4*2],[0,1,14*K]]),(Wd,H))
S=cv2.resize(cv2.GaussianBlur(cv2.resize(S,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),9),(Wd,H));S[1350*K:]=0
rgba[:,:,:3]=over(rgba[:,:,:3],np.zeros_like(im),(S*.6).astype(np.uint8))
R=rgba[y0:y0+hh,x0:x0+ww];a=mk[:,:,None].astype(np.float32)/255
R[:,:,:3]=R[:,:,:3]*(1-a)+p*a;R[:,:,3]=np.maximum(R[:,:,3],mk)
top=(1375-LEN-40);rgba=rgba[top*K:2090*K,100*K:1310*K]
o=cv2.resize(rgba,None,fx=.5,fy=.5*.88,interpolation=cv2.INTER_AREA).astype(np.float32)
f=o[:,:,:3]/255;pm=(o[:,:,3:]/255);f=np.clip(f*1.0,0,1);dark=(f.max(2,keepdims=True)<.75);f=np.where(dark,np.clip(f**1.12*1.06,0,1),f);o[:,:,:3]=f*255
cv2.imwrite('printer_small.png',o.clip(0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,3])
print(o.shape)
