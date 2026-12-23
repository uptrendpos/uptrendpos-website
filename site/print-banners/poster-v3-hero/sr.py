import zipfile,pickle,numpy as np,onnx,onnxruntime as ort,cv2,sys,time
from collections import OrderedDict
from onnx import helper as H,TensorProto as T,numpy_helper as N
def load(p):
    z=zipfile.ZipFile(p);root=z.namelist()[0].split('/')[0]
    def rebuild(st,off,size,stride,*a):
        n=int(np.prod(size)) if size else 1
        return np.lib.stride_tricks.as_strided(st[off:],size,[s*st.itemsize for s in stride]).copy()
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if n=='_rebuild_tensor_v2':return rebuild
            if n=='OrderedDict':return OrderedDict
            if n=='FloatStorage':return 'f4'
            if n=='HalfStorage':return 'f2'
            raise pickle.UnpicklingError(m+n)
        def persistent_load(s,pid):
            return np.frombuffer(z.read(f'{root}/data/{pid[2]}'),dtype=pid[1])
    d=U(z.open(f'{root}/data.pkl')).load();return d.get('params',d)
a=load('realesr-general-x4v3.pth');b=load('realesr-general-wdn-x4v3.pth')
w=.45;sd={k:(a[k]*w+b[k]*(1-w)).astype('f4') for k in a}
ids=sorted({int(k.split('.')[1]) for k in sd});nodes=[];init=[];cur='x'
for i in ids:
    W=sd[f'body.{i}.weight'];o=f'h{i}'
    if W.ndim==4:
        init+= [N.from_array(W,f'w{i}'),N.from_array(sd[f'body.{i}.bias'],f'b{i}')]
        nodes.append(H.make_node('Conv',[cur,f'w{i}',f'b{i}'],[o],pads=[1,1,1,1]))
    else:
        init.append(N.from_array(W.reshape(-1,1,1),f'w{i}'));nodes.append(H.make_node('PRelu',[cur,f'w{i}'],[o]))
    cur=o
init.append(N.from_array(np.array([1,1,4,4],'f4'),'sc'))
nodes+=[H.make_node('DepthToSpace',[cur],['ps'],blocksize=4,mode='CRD'),H.make_node('Resize',['x','','sc'],['up'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'),H.make_node('Add',['ps','up'],['y'])]
g=H.make_graph(nodes,'g',[H.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[H.make_tensor_value_info('y',T.FLOAT,[1,3,None,None])],init)
m=H.make_model(g,opset_imports=[H.make_opsetid('',17)]);m.ir_version=9
s=ort.InferenceSession(m.SerializeToString())
for f in sys.argv[1:]:
    t=time.time();im=cv2.imread(f+'-image.jpg');h,wd=im.shape[:2];out=np.zeros((h*4,wd*4,3),np.uint8);S=320;P=12
    pad=cv2.copyMakeBorder(im,P,P+S,P,P+S,cv2.BORDER_REFLECT)
    for y in range(0,h,S):
        for x in range(0,wd,S):
            c=pad[y:y+S+2*P,x:x+S+2*P][:,:,::-1].astype('f4')/255
            r=s.run(None,{'x':c.transpose(2,0,1)[None]})[0][0].transpose(1,2,0)[P*4:-P*4,P*4:-P*4,::-1]
            r=(r.clip(0,1)*255).astype(np.uint8);yy=min(S*4,h*4-y*4);xx=min(S*4,wd*4-x*4);out[y*4:y*4+yy,x*4:x*4+xx]=r[:yy,:xx]
    cv2.imwrite(f+'_4x.png',out,[cv2.IMWRITE_PNG_COMPRESSION,1]);print(f,time.time()-t,flush=True)
