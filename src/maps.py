# Mapas de la página: geometría desde el KMZ y las coordenadas informadas por la empresa
import json,math
from PIL import Image
import numpy as np
from pyproj import Transformer
G=json.load(open('kmz/geo.json'))['inc']; F=Transformer.from_crs(4326,32719,always_xy=True).transform; B=Transformer.from_crs(32719,4326,always_xy=True).transform
x0,y0=F(-70.38,-33.22); x1,y1=F(-70.22,-33.10)
SX=lambda e,n:((e-x0)/(x1-x0)*900,(y1-n)/(y1-y0)*823)
def geo(name,k=0): return [F(*q) for q in [g for g in G if g[0].startswith(name)][k][2]]
def simp(P,e):
    if len(P)<3: return P
    a,b=P[0],P[-1]; L=math.dist(a,b) or 1e-9
    if a==b: 
        m=len(P)//2; return simp(P[:m+1],e)[:-1]+simp(P[m:],e)
    d=[abs((b[0]-a[0])*(a[1]-p[1])-(a[0]-p[0])*(b[1]-a[1]))/L for p in P]; i=max(range(len(P)),key=d.__getitem__)
    return simp(P[:i+1],e)[:-1]+simp(P[i:],e) if d[i]>e else [a,b]
def path(P,f,e=8,z=False): return 'M'+'L'.join('%g %g'%tuple(round(v,1) for v in f(*p)) for p in simp(P,e))+('z' if z else '')
# ---------- plano de la planta: 1 unidad = 2 m
E0,N1=374640,6328990; PX=lambda e,n:((e-E0)/2,(N1-n)/2)
P=dict(bom=F(-70.33674253688926,-33.17315681713503),cat=(375387,6328730),imp=(375393,6328771),rea=(375339,6328598),cla=(375370,6328609),cut=(375640,6328564),ccf=(375671,6328644),pis=(375968,6328791),dren=(376102,6328800),con=(375364,6328347),zan=(375337,6328403))
if __name__=='__main__':
    for k,v in P.items(): print(k,[round(a) for a in v],'plano',[round(a) for a in PX(*v)],'sitio',[round(a,1) for a in SX(*v)])
    for k,v in dict(machos=(378755.57,6329189.83),vent=(378651,6329123),acc=(378513.56,6329100),km42=(377241,6331020),dol=(375685,6329694),emb=(379630,6331210),pc=(375344,6325738),vto=(375389,6327676),vt1=(375005,6325957)).items(): print(k,[round(a,1) for a in SX(*v)],[round(a) for a in PX(*v)])
    # imagen de la cuenca completa, de la mina al mar
    L0,L1,A0,A1=-71.66,-70.20,-33.86,-33.09; W=1500; H=round(W*(A1-A0)/(L1-L0)/math.cos(math.radians(33.5)))
    lo=np.linspace(L0,L1,W); la=np.linspace(A1,A0,H); LO,LA=np.meshgrid(lo,la); XX,YY=F(LO,LA)
    R='mapocho-2026/report/img/'
    lw=np.asarray(Image.open(R+'base_cuenca.jpg').convert('RGB')).astype(np.float32); up=np.asarray(Image.open(R+'base_28nov.jpg').convert('RGB')).astype(np.float32)
    def samp(a,x,y):
        h,w=a.shape[:2]; ok=(x>=0)&(x<=w-1)&(y>=0)&(y<=h-1); xi=np.clip(x,0,w-1.001); yi=np.clip(y,0,h-1.001); i,j=yi.astype(int),xi.astype(int); u,v=(xi-j)[...,None],(yi-i)[...,None]
        return (a[i,j]*(1-u)+a[i,j+1]*u)*(1-v)+(a[i+1,j]*(1-u)+a[i+1,j+1]*u)*v,ok
    a,oa=samp(lw,(LO+71.7)/1.3*1182,(-33.3-LA)/.6*547)
    ux=758.6+250+(XX-375364)/25.707; uy=292+130-(YY-6328347)/25.705; b,ob=samp(up,ux,uy)
    m=oa&ob; print('solape',a[m].mean(0),b[m].mean(0),H)
    # igualar tono de la base inferior al de la superior con media y desviación
    a2=(a-a[m].mean(0))/a[m].std(0)*b[m].std(0)+b[m].mean(0); k=.6; a=a*(1-k)+np.clip(a2,0,255)*k
    w=np.where(ob,np.clip(np.minimum.reduce([ux,1499-ux,1615-uy,np.full_like(ux,60)])/60,0,1),0)[...,None]; w=np.where(oa[...,None],w,ob[...,None]*1.)
    im=a*(1-w)+b*w; none=~(oa|ob); print('sin dato',none.mean()); im[none]=(214,214,206)
    Image.fromarray(np.clip(im,0,255).astype('uint8')).save('../img/cuenca.jpg',quality=80,optimize=True,progressive=True)
