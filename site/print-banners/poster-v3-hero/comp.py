import cv2,numpy as np
K=4
def poly(shape,pts,blur=0,soft=0):
    m=np.zeros(shape[:2],np.uint8);cv2.fillPoly(m,[np.round(np.array(pts)*16).astype(np.int32)],255,cv2.LINE_AA,4)
    return cv2.GaussianBlur(m,(0,0),blur) if blur else m
def over(base,top,m):
    a=m[:,:,None].astype(np.float32)/255;return (base*(1-a)+top*a).astype(np.uint8)
# ---------- laptop (padded 60px left)
im=cv2.imread('7e357476_4x.png');m=cv2.imread('7e357476_m.png',0)
PL=60;Y0,Y1=500,2240
im=im[Y0*K:Y1*K];m=m[Y0:Y1]
j=np.zeros((im.shape[0],im.shape[1]+PL*K,3),np.uint8);j[:,PL*K:]=im
M=np.zeros((m.shape[0],m.shape[1]+PL),np.uint8);M[:,PL:]=m
P=lambda x,y:((x+PL)*K,(y-Y0)*K)
# brighten
f=j.astype(np.float32)/255;f=np.clip(f,0,1)**.78;f=np.clip((f-.03)*1.12,0,1);j=(f*255).astype(np.uint8)
g=cv2.cvtColor(j,cv2.COLOR_BGR2GRAY)[:,:,None];j=(j*.5+g*.5).astype(np.uint8)
M=cv2.resize(M,(j.shape[1],j.shape[0]),interpolation=cv2.INTER_CUBIC)
M=np.clip((M.astype(np.float32)-110)*2.4,0,255).astype(np.uint8)
# hard geometry for lid: silver edge then bezel
lid=[P(-41,556),P(-37,546),P(-26,540),P(1064,518),P(1076,521),P(1080,532),P(1039,1222),P(1000,1236),P(215,1420),P(80,1478),P(76,1470)]
M=np.maximum(M,poly(j.shape,lid))
lidm=poly(j.shape,lid);M[: (1200-Y0)*K]=np.minimum(M[: (1200-Y0)*K],lidm[: (1200-Y0)*K])
# keep left of lid clean
lo=cv2.resize(M,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);lo=cv2.GaussianBlur(lo,(0,0),4)
lo=np.clip((cv2.resize(lo,(M.shape[1],M.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)-160)*7,0,255).astype(np.uint8);M[(1500-Y0)*K:]=lo[(1500-Y0)*K:]
M=np.minimum(M,255-poly(j.shape,[P(1200,1880),P(1440,1795),P(1440,2240),P(800,2240)]))
pb=poly(j.shape,[P(405,1840),P(535,1840),P(535,1920),P(405,1920)],blur=6);y_,x_=(1835-Y0)*K,(400+PL)*K;pt=cv2.resize(cv2.medianBlur(cv2.resize(j[y_:y_+90*K,x_:x_+140*K],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),45),(140*K,90*K));j[y_:y_+90*K,x_:x_+140*K]=over(j[y_:y_+90*K,x_:x_+140*K],pt,pb[y_:y_+90*K,x_:x_+140*K])
left=poly(j.shape,[P(-60,500),P(-41,556),P(76,1470),P(80,1500),P(-60,1500)]);M=np.minimum(M,255-left)
j=over(j,np.full_like(j,(168,164,160)),poly(j.shape,[P(-41,556),P(-37,546),P(-26,540),P(1064,518),P(1076,521),P(1080,532),P(1066,560),P(120,1470),P(80,1478),P(76,1470)]))
bez=[P(-35,560),P(-31,550),P(-22,546),P(1062,524),P(1071,527),P(1074,535),P(1034,1218),P(975,1232),P(215,1420),P(84,1470)]
bz=np.full_like(j,(30,27,25));j=over(j,bz,poly(j.shape,bez))
sc=cv2.imread('screen.png');h,w=sc.shape[:2]
q=np.float32([P(8,592),P(1052,572),P(1017,1168),P(112,1384)])
# aspect-true screen area
H_=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q)
sw=cv2.warpPerspective(cv2.GaussianBlur(sc,(0,0),.8),H_,(j.shape[1],j.shape[0]),flags=cv2.INTER_AREA)
j=over(j,sw,poly(j.shape,q))
# subtle glass sheen
sh=poly(j.shape,[P(640,580),P(1052,572),P(1030,960)],blur=60)//14
j=over(j,np.full_like(j,255),np.minimum(sh,poly(j.shape,q)))
# squash vertically
nh=int(j.shape[0]*.86);lap=cv2.resize(np.dstack([j,M]),(j.shape[1],nh),interpolation=cv2.INTER_AREA)
s=3/4;lap=cv2.resize(lap,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
cv2.imwrite('laptop.png',lap,[cv2.IMWRITE_PNG_COMPRESSION,3])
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
sm=cv2.medianBlur(cv2.resize(g,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.uint8),31);sm=cv2.GaussianBlur(sm,(0,0),8)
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
pw=cv2.imread('receipt.png').astype(np.float32);ph,pwid=pw.shape[:2]
LEN=905;W2=592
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
cv2.imwrite('printer.png',cv2.resize(rgba,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA),[cv2.IMWRITE_PNG_COMPRESSION,3])
for f in ('laptop','printer'):
    a=cv2.imread(f+'.png',-1);print(f,a.shape);a=cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);al=a[:,:,3:]/255.
    cv2.imwrite(f+'_v.jpg',(a[:,:,:3]*al+np.array([250,240,228])*(1-al)).astype(np.uint8))
