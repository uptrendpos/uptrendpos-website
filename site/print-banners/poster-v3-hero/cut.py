import numpy as np,cv2,onnxruntime as ort,os,sys
s=ort.InferenceSession(os.path.expanduser('~/.u2net/isnet-general-use.onnx'))
inn=s.get_inputs()[0].name
for f in sys.argv[1:]:
    im=cv2.imread(f+'-image.jpg');h,w=im.shape[:2]
    x=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255-.5
    o=s.run(None,{inn:x.transpose(2,0,1)[None]})[0][0,0];o=(o-o.min())/(o.max()-o.min())
    m=cv2.resize((o*255).astype(np.uint8),(w,h),interpolation=cv2.INTER_CUBIC);cv2.imwrite(f+'_m.png',m)
    a=(m/255.)[:,:,None];cv2.imwrite(f+'_c.jpg',(im*a+np.array([255,0,255])*(1-a)).astype(np.uint8))
