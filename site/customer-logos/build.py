from PIL import Image, ImageFilter
import numpy as np
from collections import deque
import cv2
U='/mnt/user-data/uploads/'
def ss(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def trim(im,th=8):
    a=np.asarray(im)[...,3]; ys=np.where((a>th).any(1))[0]; xs=np.where((a>th).any(0))[0]
    return im.crop((xs[0],ys[0],xs[-1]+1,ys[-1]+1))
# 1 Mian Electronics: clean the JPEG halo, crisp edge, original colours kept
b=cv2.bilateralFilter(cv2.imread('up_me.png'),7,28,5)[...,::-1]
I=cv2.resize(b,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).astype(float)
ink=1-I.min(axis=2)/255
a0=np.clip(ink/0.92,0,1)
# colour from solid ink only, spread to the edge (normalised blur), so no pale halo and no speckle
w=np.where(a0>0.86,1.0,0.0); w=cv2.erode(w,np.ones((3,3)))+1e-6
def nb(sig): 
    d=cv2.GaussianBlur(w,(0,0),sig); return np.dstack([cv2.GaussianBlur(I[...,k]*w,(0,0),sig)/np.maximum(d,1e-9) for k in range(3)]),d
C1,d1=nb(4.0); C2,_=nb(12.0); t=np.clip(d1/0.08,0,1)[...,None]; C=np.clip(C1*t+C2*(1-t),0,255)
al=ss(cv2.GaussianBlur(a0,(0,0),3.2),0.40,0.60)
me=Image.fromarray(np.dstack([C,al*255]).astype('uint8'),'RGBA')
A=np.asarray(me).copy(); n,lab,st,_=cv2.connectedComponentsWithStats((A[...,3]>20).astype('uint8'))
for k in range(1,n):
    if st[k,4]<900: A[lab==k,3]=0
me=trim(Image.fromarray(A)); me.save('m_me.png'); print('me',me.size)
# 2 IB: take the cream paper away, keep the glass mark
g=cv2.imread('up_ib.png')[...,::-1][62:396,118:418].astype(float)
bg=np.array([245.,244.,239.]); d=np.abs(g-bg).max(axis=2)
light=(d<16).astype('uint8'); h,w=light.shape
f=light.copy()*1; mask=np.zeros((h+2,w+2),'uint8'); f2=(light*255).copy()
for x in range(0,w,3):
    for y in (0,h-1):
        if f2[y,x]==255: cv2.floodFill(f2,mask,(x,y),128)
for y in range(0,h,3):
    for x in (0,w-1):
        if f2[y,x]==255: cv2.floodFill(f2,mask,(x,y),128)
out=(f2==128)
# light holes inside the mark that are paper, not metal
n,lab,st,_=cv2.connectedComponentsWithStats(((f2==255)).astype('uint8'))
hole=np.zeros_like(out)
for k in range(1,n):
    if st[k,4]>60 and d[lab==k].mean()<9: hole|=(lab==k)
al=1-cv2.GaussianBlur((out|hole).astype('float32'),(0,0),0.9)
al=ss(al,0.25,0.8)
ib=trim(Image.fromarray(np.dstack([np.clip(g*255/bg,0,255),al*255]).astype('uint8'),'RGBA')); ib.save('m_ib.png'); print('ib',ib.size)
# 3 Chaudhary: sign + English name, pure white ground
c=np.asarray(Image.open(U+'ea66bf64-image.jpg').convert('RGB')).astype(float)[288:1090,135:1512]
c=np.clip((c-8)*255/(243-8),0,255); 
near=(c.min(axis=2)>236); c[near]=255
Image.fromarray(c.astype('uint8')).save('m_ch.png'); print('ch',c.shape)
# 4 SA Traders
s=Image.open(U+'58b65db2-image.png').convert('RGB').crop((165,165,3676,1004)); s.save('m_sa.png'); print('sa',s.size)
