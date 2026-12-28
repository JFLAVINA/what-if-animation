import sys,os,time,subprocess as sp

import cels as f,moderngl as gl,numpy as np
from PIL import Image,ImageDraw,ImageColor
from math import *
from functools import lru_cache
g=gl.create_standalone_context()
N=1080
fb=g.simple_framebuffer((N,N*16//9));fb.use()
g.enable(gl.DEPTH_TEST|gl.BLEND)
P=g.program(vertex_shader="""#version 330
in vec3 pos,nor;in vec4 a,b,c,col;uniform int stage;uniform mat4 vp,sun;uniform float t;
out vec3 w,n,uv;flat out vec4 color;
float h(vec2 v){return .037*sin(2.5*v.x+v.y+t*2.)+.049*cos(v.y*3.-t*1.6)+.011*sin(dot(v,vec2(6,7))+t*3.);}
void main(){
 mat3 m=mat3(a.xyz,b.xyz,c.xyz);
 w=m*pos+vec3(a.w,b.w,c.w);uv=pos;n=normalize(transpose(inverse(m))*nor);color=col;
 if(col.w==2.){float y=h(w.xz);n=normalize(vec3(y-h(w.xz+vec2(.03,0)),.03,y-h(w.xz+vec2(0,.03))));w.y+=y;}
 gl_Position=stage==1?sun*vec4(w,1):vp*vec4(w.x,stage==2?-w.y:w.y,w.z,1);}
""",fragment_shader="""#version 330
in vec3 w,n,uv;flat in vec4 color;out vec4 F;uniform vec3 eye;uniform float t,dark;uniform sampler2D cel;
uniform sampler2DShadow depthmap;
uniform sampler2D oceanview;
uniform mat4 sun;
uniform int stage;
float hash(vec2 p){
 vec3 p3=fract(vec3(p.xyx)*.1031);p3+=dot(p3,p3.yzx+33.33);
 return fract((p3.x+p3.y)*p3.z);
}
float noise(vec2 p){
 vec2 i=floor(p),u=fract(p);u=u*u*(3.-2.*u);
 return mix(mix(hash(i),hash(i+vec2(1,0)),u.x),mix(hash(i+vec2(0,1)),hash(i+1.),u.x),u.y);
}
float shade(vec3 x,float d){
 vec3 q=(sun*vec4(x,1.)).xyz*.5+.5;
 if(any(greaterThan(abs(q.xy-.5),vec2(.49))))return 1.;
 q.z-=.00027+.0004*(1.-d);
 float v=0.;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)
 v+=texture(depthmap,q+vec3(float(i),float(j),0.)*.00069);
 return v/9.;
}
void main(){
 vec3 V=normalize(eye-w),L=normalize(vec3(-.75,1,.44)),A=color.rgb,B=normalize(n);
 float m=color.a,dist=length(eye-w),alpha=1.;
 if(stage==2 && w.y<-.015 && m!=3.)discard;
 if(m==5.){F=texture(cel,vec2(.5+uv.x*.5,.5-uv.y*.5));if(F.a<.45 || (stage==1 && w.z< -5.))discard;return;}
 if(stage==1){if(m==3.||m==6.)discard;F=vec4(1);return;}
 if(m==3.){
 float y=clamp(-V.y+.09,0.,1.);
 vec3 sky=mix(vec3(1,.88,.65),mix(vec3(.26,.8,.99),vec3(.032,.22,.64),y),smoothstep(0.,.48,y));
 float glow=.69*pow(max(dot(-V,normalize(vec3(-.32,.46,-1.))),0.),35.);
 F=vec4((sky+vec3(.76,.51,.26)*glow)*(1.-.59*dark),1.);return;}
 float diff=max(0.,dot(B,L)),lit=stage==1?1.:shade(w,diff);
 float fres=pow(1.-abs(dot(B,V)),3.);
 vec2 p=w.xy+.61*w.zy+vec2(w.z*.42,w.z);
 float grain=noise(p*84.);
 if(m==2.){
 vec2 v=w.xz;
 vec2 rip=vec2(noise(v*7.+t*.77),noise(v*13.-t*.65))-.5;
 B=normalize(B+vec3(rip.x,.0,rip.y)*.145);
 vec2 st=gl_FragCoord.xy/vec2(1080.,1920.);
 vec3 ref=texture(oceanview,st+B.xz*vec2(.063,.118)+rip*.007).rgb;
 float wave=noise(v*.78+t*.12)+noise(v*2.4-t*.33)*.29;
 A=mix(vec3(.005,.18,.32),vec3(.03,.76,.75),wave*.83);
 A=mix(A,ref,.32+.47*fres);
 float sparkle=max(dot(B,normalize(V+normalize(vec3(-.32,.47,-1.)))),0.);
 A+=vec3(1,.96,.77)*pow(sparkle,219.)*.79;
 float boat=length(v/vec2(1.5,.667));
 float foam=abs(boat-1.-.051*sin(12.*v.x+t*3.)-.12*rip.x);
 A+=smoothstep(.0,.11,.11-foam)*(.34+grain*.65);
 A*=mix(.59,1.,lit)*(1.-.32*exp(-boat*boat));
 }else{
 float spec=max(0.,dot(B,normalize(L+V)));
 if(m==1.){
 vec2 coord=abs(B.y)>.6?w.xz:w.xy;
 if(w.y<.02 && t>=43.&&t<52.5)coord=coord.yx;
 float swirl=noise(coord*vec2(2.,6.));
 float lines=sin(coord.y*230.+swirl*15.+3.*noise(coord*vec2(4,38)));
 A*=.82+.16*swirl+.075*lines+.09*grain;
 }else A*=.97+.055*grain;
 if(m==8.){
 vec2 brick=vec2(atan(uv.x,uv.z)*2.55,uv.y*6.);
 brick.x+=.5*mod(floor(brick.y),2.);
 vec2 edge=abs(fract(brick)-.5);
 A*=1.-.24*smoothstep(.457,.5,max(edge.x,edge.y))+.08*(hash(floor(brick))-.5);
 }
 if(m==9.)A*=.85+.14*noise(p*48.)+.09*grain;
 vec3 H=reflect(-V,B);
 float gloss=m==4.?.76:m==8.?.31:.09;
 A*=vec3(.44,.51,.65)+B.y*.08+vec3(.72,.61,.45)*diff*lit;
 A+=vec3(1.,.93,.76)*pow(spec,m==4.?73.:28.)*gloss*lit;
 A+=mix(vec3(.035,.19,.23),vec3(.74,.94,1.),smoothstep(-.14,.18,H.y))*gloss*(.09+.35*fres);
 if(w.y<1.2 && m!=6.)A+=vec3(.02,.11,.13)*pow(noise(p*7.+t*.44),3.)*(1.-diff);
 if(t>=43.&&t<52.5){
 float stripe=w.x-w.z*.56+w.y*.68;
 float beam=smoothstep(-2.,-.9,stripe)*(1.-smoothstep(1.,2.,stripe));
 A+=vec3(.22,.132,.05)*beam;
 if(m==6.){float a=abs(w.x-w.y*.35+2.71);alpha=.08+.27*fres+.28*(1.-smoothstep(.04,.15,a));A+=.45;}
 }
 }
 F=vec4(mix(A,vec3(.68,.87,.98),smoothstep(12.,48.,dist)*.67)*(1.-dark*.43),alpha);
}
""")
tex=g.texture((1024,1024),4);tex.use()
portraits=[tex,g.texture((1024,1024),4)]
shadow=g.depth_texture((2048,2048));shadow.repeat_x=shadow.repeat_y=False
sunfb=g.framebuffer(depth_attachment=shadow)
water=g.texture((540,960),3);water.repeat_x=water.repeat_y=False
mirror=g.framebuffer([water],g.depth_renderbuffer((540,960)))
P['depthmap'].value=1;P['oceanview'].value=2
D=np.array([-.75,1.,.44]);D/=np.linalg.norm(D)
R=np.cross([0,1,0],D);R/=np.linalg.norm(R)
U=np.cross(D,R)
sun=np.eye(4);sun[:3,:3]=[R/6,U/6,-D/19];sun[:3,3]=-sun[:3,:3]@np.array([0,1.8,-1])
P['sun'].write(sun.T.astype('f').tobytes())
batches=[]
meshes={};items={}
def mesh(name,arr):
 buf=g.buffer(reserve=16000*64)
 meshes[name]=(g.vertex_array(P,[(g.buffer(np.array(arr,'f').tobytes()),'3f 3f','pos','nor'),(buf,'4f 4f 4f 4f /i','a','b','c','col')]),buf)
 items[name]=[]
def grid(name,u,v,func):
 rows=[[func(i/u,j/v) for i in range(u+1)] for j in range(v+1)]
 ar=[]
 for j in range(v):
  for i in range(u):
   a,b=rows[j][i:i+2];c,d=rows[j+1][i:i+2];ar.extend([a,b,d,a,d,c])
 mesh(name,ar)
grid('sea',320,320,lambda u,v:(2*u-1,0,2*v-1,0,1,0))
grid('plane',1,1,lambda u,v:(2*u-1,2*v-1,0,0,0,1))
def roundmesh(u,v):
 a=u*2*pi;b=v*pi-pi/2
 return (cos(a)*cos(b),sin(b),sin(a)*cos(b))*2
grid('orb',24,14,roundmesh)
grid('ring',48,8,lambda u,v:((1+.045*cos(v*tau))*cos(u*tau),sin(v*tau),(1+.045*cos(v*tau))*sin(u*tau),cos(u*tau)*cos(v*tau),sin(v*tau),sin(u*tau)*cos(v*tau)))
for key,r in [('tube',1),('roof',.02),('hull',1.32)]:
 grid(key,44,1,lambda u,v:(cos(tau*u)*(1+v*(r-1)),2*v-1,sin(tau*u)*(1+v*(r-1)),cos(tau*u),(1-r)/2,sin(tau*u)))
ar=[]
for i in range(3):
 for h in [-1,1]:
  for a,b in [(-1,-1),(1,-1),(1,1),(-1,-1),(1,1),(-1,1)]:
   q=[h,a,b];r=[h,0,0];ar.append(q[i:]+q[:i]+r[i:]+r[:i])
mesh('box',ar)
@lru_cache(None)
def rgb(c):return tuple(i/255 for i in ImageColor.getrgb('#'+c))
def obj(k,x,y,z,a,b,c,col,m=0,ang=0):
 C=cos(ang);D=sin(ang)
 items[k].append((a*C,a*D,0,x,-b*D,b*C,0,y,0,0,c,z,*rgb(col),m))
def box(*a):obj('box',*a)
def ball(*a):obj('orb',*a)
def cyl(*a):obj('tube',*a)
def bar(a,b,r,col):
 x,y,z=a;u,v,w=b;dx=u-x;dy=v-y;dz=w-z
 l=hypot(dx,dy) or .0001
 items['tube'].append((r*dy/l,-r*dx/l,0,(x+u)/2,dx/2,dy/2,dz/2,(y+v)/2,0,0,r,(z+w)/2,*rgb(col),4))
def flush():
 for k,A in items.items():
  if A:
   batches.append((k,np.array(A,'f').tobytes(),len(A),portrait));A.clear()
def draw():
 for stage,target in [(1,sunfb),(2,mirror),(0,fb)]:
  if stage==2 and 43<=t<52.5:continue
  target.use();target.clear(.39,.73,.89,1)
  P['stage'].value=stage
  if stage!=1:shadow.use(1)
  if not stage:water.use(2)
  for k,data,count,idx in batches:
   if stage and k=='sea':continue
   portraits[idx].use(0)
   vao,buf=meshes[k];buf.write(data);vao.render(instances=count)
 batches.clear()
def E(a,b):
 u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
def camera(x,y,z,h):
 P['eye'].value=(x,y,z)
 a=atan2(h-y,z);c=cos(a);s=sin(a)
 M=np.array([[1,0,0,-x],[0,c,s,-y*c-z*s],[0,-s,c,y*s-z*c],[0,0,0,1]])
 V=np.array([[3.16,0,0,0],[0,1.778,0,0],[0,0,-1.001,-.1],[0,0,-1,0]])
 P['vp'].write((V@M).T.astype('f').tobytes())
def begin():
 global art
 art=Image.new('RGBA',(1024,1024));f.d=ImageDraw.Draw(art);f.t=t;f.tr(256,256,1)
def cel(x,y,z,s):
 global portrait
 flush();portrait=1-portrait;portraits[portrait].write(art.tobytes());obj('plane',x,y,z,s,s,.01,'ffffff',5);flush()
def beat(a,b,c,d):return E(a,b)-E(c,d)
def keys(*pts):
 return pts[0][1]+sum((b[1]-a[1])*E(a[0],b[0]) for a,b in zip(pts,pts[1:]))
def acting(x,y,r,child=False):
 if child:
  look=keys((32,.16),(34,-.25),(37,-.65),(44,-.65),(46.6,-.7),(47,.95),(50,.9),(50.5,-.82),(53,-.25),(57,.21),(59,-.24))
  up=-.52+.57*beat(50,51,52,53)
  angle=keys((32,0),(36,-.05),(38,-.18),(41,.05),(46,.08),(48.6,-.16),(51.6,.08),(54,-.05),(59,.13))
  fear=0;focus=beat(34,35,39,41)+beat(46.6,47,50,51)
  blinks=[34.28,39.88,45.32,49.68,53.05,57.43]
 else:
  look=keys((0,.61),(1,.95),(2.2,.61),(2.98,1),(8,1),(11,.69),(13,.97),(15,.72),(18,1),(19,-.39),(20.8,.66),(22.55,-.84),(24.9,-.86),(25.24,.08),(27.95,.04),(28.32,.71),(30,-.14),(34,.21),(36,-.18),(41,.09),(53.7,.36),(55,-.82),(56.66,-.97),(57.04,.39),(58.5,.03))
  up=keys((0,-.25),(2.9,-.56),(3.2,.08),(6,-.11),(7.6,-.62),(9,.5),(11,1),(13,1),(14.24,-.64),(15.6,.04),(17,.2),(18.8,.96),(22.44,.84),(23,-.1),(25,-.9),(27.83,-.96),(28.43,1),(54,.8),(55.5,.03),(56.9,0),(57.35,1))
  angle=keys((0,.035),(2.64,.13),(3.43,-.18),(4.25,.09),(6.2,-.2),(8.4,.03),(11,-.2),(14.6,.13),(16.4,.22),(17.3,-.09),(20,-.2),(23.4,.13),(25,.24),(27,-.12),(28,.14),(29,-.17),(36,.08),(40,-.11),(53,.18),(54,-.15),(56,-.19),(57.5,.08),(59.9,-.08))
  fear=keys((0,0),(2.95,0),(3.32,1),(4.2,.14),(7.8,.07),(8.58,.86),(13,.94),(15,.11),(17,.06),(19,.54),(22,.73),(23,.09),(25,.26),(26,.04),(28,.12),(29,.83),(32,1),(37,.62),(41,.85),(53,1),(55,.53),(58,1))
  focus=beat(3.58,4.23,7.6,8.2)+beat(14,15,17.8,18.6)+beat(22.49,22.97,24.2,25)+beat(25.4,26,28,28.45)
  blinks=[1.82,4.33,6.61,11.72,14.47,17.25,19.84,23.36,25.64,27.47,31.22,35.44,38.26,53.51,56.7,59.48]
 shut=max(beat(u-.093,u-.017,u+.007,u+.123) for u in blinks)
 C=cos(angle);S=sin(angle)
 def pt(a,b):return x+r*(C*a-S*b),y+r*(C*b+S*a)
 def poly(arr,col):f.poly([pt(*v) for v in arr],col)
 def line(arr,w):f.line([pt(*v) for v in arr],f.K,w*r)
 def oval(a,b,w,h,col):
  poly([(a+w*cos(j*tau/48),b+h*sin(j*tau/48)) for j in range(48)],col)
 f.el(x,y,r,r,f.W,f.K,.067*r)
 if child:
  poly([(-.98,-.08),(-1,-.62),(-.6,-.99),(-.23,-.98),(.09,-1.13),(.76,-.88),(1,-.47),(.96,-.06),(.65,-.36),(.36,-.53),(.49,-.31),(-.35,-.57),(-.77,-.36)],'#773c28')
 else:
  poly([(-.99,-.09),(-.97,-.73),(.89,-.72),(.92,-.25),(.63,-.49),(.32,-.32),(.39,-.53),(-.16,-.34),(-.44,-.47),(-.74,-.25),(-.77,-.39)],f.K)
  off=.034*sin(t*9)*beat(3,3.5,7,8)+.05*beat(23,23.2,23.5,24)
  oval(0,-.94+off,.78,.52,'#ffbc1c');oval(0,-.83+off,.82,.136,'#145445');oval(0,-.679+off,1.14,.127,'#ffbc1c')
 for j in [-1,1]:
  a=.35*j+.15*look;b=.126-.125*up
  height=(.149+.053*fear-.051*focus)*(1-shut)+.008
  oval(a,b,.081+.015*fear,height,f.K)
  if child:
   for u,v in [(0,0),(.12,.03),(.06,.12)]:oval(j*(.54+u),.29+v,.024,.024,f.K)
  q=b-height-.093-.03*fear+.073*j*focus
  slope=j*(.059*focus-.065*fear)
  line([(a-.135,q+slope),(a,q-.039),(a+.135,q-slope)],.049)
 if fear>.36:
  oval(.12*look,.49-up*.039,.062+.065*fear,.037+.122*fear,f.K)
 else:
  smile=.005 if child or t<3 else -.003
  line([(.12*look+i*.039,.52-smile*i*i) for i in range(-5,6)],.048)

def kid(x,y,z,s,room=False):
 begin()
 if room:
  f.box(-42,-27,84,105,'#46deb0');f.box(-42,78,84,40,'#253459')
  for j in [-1,1]:
   f.line([(j*21,115),(j*33,228)],f.K,7);f.el(j*33,228,16,7,f.K)
  f.line([(-38,-9),(-85,-51),(-106,-146)],f.K,7);f.el(-106,-146,10,10,f.K)
  a,b=grip()
  f.line([(37,-12),(min(108,a+61),b*.38+11),(a,b)],f.K,7);f.el(a,b,10,10,f.K)
  acting(-9+17*beat(46.8,48.5,49.8,51.4),-111+3*sin(t*2)+10*beat(47,48.8,50,51),86,True)
  if t>=50:
   f.line([(37,-12),(min(108,a+61),b*.38+11),(a,b)],f.K,7);f.el(a,b,10,10,f.K)
 else:acting(0,0,206,True)
 cel(x,y,z,s)
def coast():
 obj('plane',0,24,-67,100,210,1,'ffffff',3)
 for j in range(13):
  x=(j*9+t*.45)%52-26;y=4+j%5*2.4
  for k in range(5):ball(x+k*.9,y+sin(k*.82)*.64,-26-j%3,1.4,.45+sin(k*.78)*.65,1.1,'fffdfa')
 for j in range(20):
  x=j*2-21;ball(x,0,-22,4,1.5+sin(j*8),3,'539579')
 for j in range(38):
  x=j*1.08-20;z=-16+sin(j*6);h=.58+.36*cos(j*41)
  box(x,h,z,.5,h,.72,['e67958','ffda90','97dbcd','fdf4d5'][j%4])
  obj('roof',x,2*h+.28,z,.88,.32,.94,'b24938')
  for k in [-1,1]:
   for l in range(2):box(x+k*.23,h*(.6+l*.84),z+.73,.093,h*.21,.03,'274665')
  box(x+.3,h*2+.27,z,.085,.29,.094,'c97c57')
  box(x,h*1.98,z,.53,.049,.76,'f4b276')
  for k in [-1,1]:
   box(x+k*.23,h*.36,z+.77,.135,.028,.042,'ffdc9d')
 for j in range(33):
  a=-18+j*1.12;b=-14.83-.12*cos(j)
  cyl(a,.58,b,.052,.49,.054,'643326')
  for i in range(3):ball(a+sin(i*2)*.13,1.+.28*i+.16*sin(j*7),b,.31,.41,.31,['2b805e','568e42','96ad37'][i])
 for j in range(50):ball(j*.74-19,.13,-14,.72,.38+.16*sin(j),.58,'365970')
 x=-4.5
 for j in range(5):cyl(x,.45+j*.72,-12,.68-j*.05,.37,.68-j*.05,'fbebcd' if j%2==0 else 'df4331')
 cyl(x,3.77,-12,.69,.08,.69,'26314a');cyl(x,4.12,-12,.43,.29,.43,'ffdc64',4);obj('roof',x,4.64,-12,.73,.3,.73,'b73828')
 for j in range(12):
  a=tau*j/12
  cyl(x+.62*sin(a),3.99,-12+.62*cos(a),.017,.2,.017,'172537')
  if j%2==0:cyl(x+.434*sin(a),4.12,-12+.434*cos(a),.034,.33,.034,'273846')
 obj('ring',x,4.18,-12,.62,.023,.62,'101a33')
 cyl(x,5.06,-12,.025,.28,.025,'233145')
 for j in range(3):ball(x,.89+j*1.29,-11.41-j*.088,.12,.19,.055,'233354')
 obj('sea',0,0,-10,16,1,21,'1177aa',2)
def castle(x,y,z,s):
 for i in [0,-1,1]:
  a=x+i*1.28*s;b=z+abs(i)*.41*s;r=s*(.79-abs(i)*.25);h=s*(4.66-abs(i)*1.63)
  cyl(a,y+h/2,b,r,h/2,r,'b08be6',8)
  for j in range(8):
   q=y+h*j/8
   cyl(a,q,b,r*1.02,.024*s,r*1.02,'9166c3')
  for j in range(8):
   u=tau*j/8
   ball(a+sin(u)*r,y+h-.62*s,b+cos(u)*r,.172*s,.339*s,.172*s,'ebbcff')
   ball(a+sin(u)*(r+.044*s),y+h-.62*s,b+cos(u)*(r+.044*s),.148*s,.301*s,.148*s,'342358')
   ball(a+sin(u)*(r+.075*s),y+h-.91*s,b+cos(u)*(r+.075*s),.197*s,.043*s,.197*s,'e3b3fa')
  for j in range(1,6):obj('ring',a,y+h+r*(.15+j*.37),b,r*(1.37-.201*j),.018*s,r*(1.37-.201*j),'e58b20',4)
  for j in range(3):cyl(a,y+h+j*.082*s,b,r*(1.08+j*.09),.05*s,r*(1.08+j*.09),'e9bcff')
  obj('roof',a,y+h+r*1.34,b,1.34*r,r*1.19,r*1.34,'ffb41d',4)
  ball(a,y+h+r*2.52,b,.127*s,.127*s,.127*s,'ffd63a',4)
 for j in [-1,1]:box(x+j*.89*s,y+.89*s,z+.62*s,.45*s,.89*s,.3*s,'ac77d6')
 for j in range(-4,5):box(x+j*.25*s,y+1.92*s,z+.65*s,.082*s,.2*s,.29*s,'cea3ef')
 box(x,y+1.55*s,z+.62*s,1.1*s,.27*s,.29*s,'c991f7')
 box(x,y+.48*s,z+.974*s,.448*s,.49*s,.04*s,'332354')
 ball(x,y+.935*s,z+.969*s,.448*s,.46*s,.052*s,'332354')
 for j in [-1,1]:
  for k in range(6):box(x+j*.54*s,y+(.075+k*.16)*s,z+.987*s,.092*s,.072*s,.133*s,'efadea')
 for j in range(13):
  u=j*pi/12;box(x+.54*s*cos(u),y+s*(.94+.54*sin(u)),z+.98*s,s*.108,s*.092,.13*s,'f7b5ec',0,u)
def flake(x,y,z,s,j):
 for k in range(6):
  ball(x+cos(k*5)*.28*s,y+sin(k*5)*.15*s,z+k*s*.012,s*.65,s*.26,s*.1,'ff9212' if k%2 else 'f96c11',9,j*.25+.23*sin(t*2))
def ocean():
 coast()
 if t>=32:
  u=E(32,34);v=E(34.4,36.6);r=20-14*v-4.45*E(40,43)
  if t>52:r=5.35
  kid(.252*r*(1-v),7.62+(1-u)*31+sin(t)*.27,-7,r)
 h=-6.9+1.23*E(7,10)+5.62*E(10,14)+.043*sin(t*2)
 if t>7:
  castle(2,h,-3,1)
  if 15<=t<18:
   cyl(1.54,.96,-1.04,.76,1.44,.76,'b08be6',8)
   for j in range(5):cyl(1.54,.2+j*.47,-1.04,.767,.014,.767,'9166c3')
   cyl(1.54,2.42,-1.04,.84,.08,.84,'f2c4ff')
   obj('roof',1.54,3.38,-1.04,.94,.9,.94,'ffb41d',4)
 for j in range(9):
  u=E(20+j*.47,23+j*.47)
  if u:flake(-3.65+j*.89,11*(1-u)+.16+.07*sin(t*2+j),-1-j%3*.83,.46+j*.043,j)
 for a,x,z in [(8,2,-3),(11.4,2,-3),(23,-2,-1),(24.4,-.8,-1),(59,-1.85,.4),(59,1.85,.4)]:
  u=(t-a)/1.55
  if 0<u<1:
   for j in range(55):
    r=.045*(1-u);ball(x+sin(j*7)*u*1.88,u*(1-u)*6*abs(sin(j*31)),z+cos(j)*u,r,r*2,r,'b9f8ff',4)
   obj('ring',x,.066,z,1.9*u,.018,1.2*u,'c5ffff')
def oliver():
 y=.09+.051*cos(t*1.6)+.026*sin(t*2.6)
 obj('hull',0,y,0,1.27,.235,.56,'c73523',1)
 for j in range(9):
  z=j*.14-.56;box(0,y+.195,z,1.53*sqrt(1-(z/.72)**2),.018,.068,'edb56e' if j%2 else 'd79655',1)
  for a in [-1,1]:
   ball(a*1.38*sqrt(1-(z/.72)**2),y+.214,z,.014,.006,.014,'614334',4)
 for j in range(18):
  a=tau*j/18
  ball(1.575*cos(a),y+.145,.69*sin(a),.023,.023,.023,'ffdd85',4)
 for a in [-1,1]:
  cyl(a*1.35,y+.286,0,.026,.06,.026,'46556b',4)
  bar((a*1.35-.08,y+.35,0),(a*1.35+.08,y+.35,0),.023,'dfdfd0')
 for j in range(4):obj('ring',.98,y+.232+j*.026,.17,.166,.014,.122,'c79048')
 for j in range(6):ball(.97+.16*cos(j),y+.321,.17+.12*sin(j),.026,.016,.026,'f1cc88')
 obj('ring',0,y+.23,0,1.65,.041,.733,'ffcb79',4)
 obj('ring',0,y+.11,0,1.55,.019,.68,'ffe6c1')
 box(-.46,y+.4,-.19,.32,.04,.315,'985135',1)
 for i in [-1,1]:box(-.46+i*.24,y+.31,-.19,.035,.09,.25,'612a20')
 bx=-1.12+.13*E(3,4)
 cyl(bx,y+.36,0,.135,.15,.135,'b9cedb',4);ball(bx,y+.51,0,.138,.018,.138,'37415c');obj('ring',bx,y+.52,0,.138,.013,.138,'f6eddf',4)
 for j in range(2):obj('ring',bx,y+.25+j*.198,0,.138,.009,.138,'667a8b',4)
 for j in range(12):
  a=j*pi/12;b=a+pi/12
  bar((bx+.14*cos(a),y+.462+.208*sin(a),.024),(bx+.14*cos(b),y+.462+.208*sin(b),.024),.008,'525e6e')
 begin()
 knee=E(22.5,23.3)-E(25,26)+E(54,55)
 stride=beat(14,14.22,15.8,16)+beat(17,17.2,18.8,19)
 H=34+21*E(5,6.7)-20*knee+1.03*sin(t*2.75)+2.4*sin(4*pi*t)*stride-5*beat(4.65,5.13,5.2,5.95)-7*beat(25,25.48,25.95,26.81)-5*beat(58.7,59.14,59.32,60)
 L=-43-11*E(4,6)+16*E(10,12)+71*(E(14,16)-E(17,19))+30*E(25,27)
 for i in [-1,1]:
  a=-43+i*20+12*(1-E(5,6))-11*E(4,6)+16*E(10,12)
  lift=0
  for start,step,duration in [(14,71,2),(17,-71,2),(25,30,2)]:
   for k in range(2 if abs(step)>40 else 1):
    order=(i*step<0)
    u=start+(k*2+order)*duration/(4 if abs(step)>40 else 2)
    phase=E(u,u+duration/(4 if abs(step)>40 else 2))
    a+=step*phase/(2 if abs(step)>40 else 1)
    lift+=sin(pi*phase)*10
  f.line([(L,-H),(a+13*(1-E(5,6))+i*7*knee+lift*.58,-H*.46),(a,-lift)],f.K,4);f.el(a,-lift,8,4,f.K)
  ball(a*.01,y+.219,.16,.12,.008,.072,'502c26')
 lean=keys((0,1),(2.9,4),(3.36,14),(4.3,-6),(5.1,6),(6.7,-12),(8,-6),(11,-10),(13,1),(14.5,12),(16.39,8),(17.3,-7),(19,2),(22,0),(23,-9),(24.8,3),(25.7,10),(27.4,1),(29,-6),(33,1),(38,0),(39.7,6),(41,-7),(54,-8),(55,-14),(57,6),(59,-8))
 shoulder=L+lean
 def cloth(a,b,h,k,col):
  f.poly([(L+a+lean*h/46,-H-h),(L+b+lean*h/46,-H-h),(L+b+lean*k/46,-H-k),(L+a+lean*k/46,-H-k)],col)
 cloth(-16,16,0,46,'#172957')
 for i in [-16,4]:cloth(i,i+12,2,46,'#ff671c')
 cloth(-16,16,14,19,f.K)
 cloth(-4,4,13,20,'#ffbd23')
 acting(shoulder+lean*.34,-H-81+abs(lean)*.23+sin(t*2.3),36)
 down=E(13,14.4);pull=E(3,4)-E(10,12)
 ax=(shoulder+28+7*beat(3,3.34,4.11,4.62))*(1-down)-54*down;ay=(-H-23+11*beat(3,3.4,4.1,4.6)-6*beat(5.5,6.6,8,9))*(1-down)-24*down
 def blend(a,b,u):return tuple(m+(n-m)*u for m,n in zip(a,b))
 for i in [-1,1]:
  hand=blend((ax+6*i,ay-5*i),(shoulder+i*(28+4*sin(4*pi*t)*stride),-H+7+i*3*sin(t*4)),E(14.22,14.71))
  if i==1:hand=blend(hand,(74,-92),E(15,16.3)-E(16.7,18))
  hand=blend(hand,(shoulder+i*29,-H-122),knee if t<30 else 0)
  hand=blend(hand,(L+i*12,-92+63*(1-E(26,27))),E(25,26)-E(30,31))
  if i==1:hand=blend(hand,(L+55+7*sin(t*8),-173+3*sin(t*5)),E(38,39.5)-E(40,41))
  if t>52:hand=blend(hand,(L+i*42,-4),E(53.8,54.7))
  reach=beat(15,16.3,16.7,18) if i==1 else 0
  elbow=((shoulder+i*13+hand[0])/2+i*(14-19*reach),(-H-36+hand[1])/2+10+6*reach)
  f.line([(shoulder+i*13,-H-36),elbow,hand],f.K,4);f.el(*hand,6,6,f.K)
 cel(0,y+.244,.16,2.56)
 def rod(u):return (ax*.01+1.2*u,y+.244-.01*ay+.06*down+(.97-.57*pull)*(1-down)*u+.28*pull*sin(pi*u),.13)
 bar(rod(-.13),rod(.072),.029,'56281b')
 ball(*rod(-.13),.033,.033,.034,'da993e',4)
 for i in range(14):bar(rod(i/14),rod((i+1)/14),.021-.011*i/14,'632718')
 a,b,c=rod(.09);ball(a,b-.11,c,.078,.078,.085,'a7b5c8',4)
 ball(a,b-.11,c+.065,.056,.056,.022,'344357',4)
 ball(a,b-.11,c+.088,.023,.023,.018,'ffbd37',4)
 for j in [2,5,8,11,13]:ball(*rod(j/14),.022,.023,.022,'ffc456',4)
 if t<14:bar(rod(1),(2,max(.01,-.25+1.23*E(7,10)+5.62*E(10,14)),-3),.006,'f8fcff')
 if t>24.5:flake(L*.01+.36*E(30,31),y+.244+.92+2*(1-E(24.5,25.5))-.63*(1-E(26,27))-.87*E(30,31),.22,.135,0)
def net(x,y,z,s):
 obj('ring',x,y,z,s,.045*s,s*.76,'195df3',4)
 def pt(i,k):return x+s*cos(i)*k,y+s*1.37*(1-k*k),z+s*.76*sin(i)*k
 for j in range(24):
  a=(j+.5)*tau/24
  for h in range(1,9):
   k=h/8;bar(pt(a,k),pt(a,k-.125),s*.0036,'2580ca')
   bar(pt(a,k),pt(a+tau/24,k),s*.0036,'2179bd')
def grip():
 a=E(48,49.7);b=E(50,52.4)
 return 72+2*a-146*b,53+23*a-116*b
def room():
 box(0,2,-4,12,14,.1,'f6bd8e')
 for j in range(24):box(-6+j*.52,4,-3.89,.012,6,.015,'e7a87d')
 box(0,6.65,-3.78,9,.09,.17,'fff4ca')
 box(0,6.85,-3.78,9,.04,.14,'fff4ca')
 for i in [-1,1]:
  box(2.43+i*1.48,2.2,-2.68,.06,2.21,.52,'9d542f',1)
  box(-.98+.79*i,1,.914,.64,.61,.015,'7f392b',1)
  box(-.98+.79*i,1,.933,.591,.56,.013,'af5c32',1)
 for j in range(3):obj('ring',1,.041,1,2.61-j*.15,.005,1.37-j*.08,'60bdca')
 for j in range(23):
  a=-2.24+j*.11
  ball(a,2.17,.593,.09,.057+.033*cos(j),.093,['edbc81','a07ca4','6488a4'][j%3])
  ball(a,2.21+(.66*t+j*.294)%1.38,.612,.009+j%4*.004,.012+j%4*.004,.01,'acf2ff',4)
 for j in range(2):
  a=1.42+j*.56
  box(a,5.25,-3.72,.23,.289,.048,'ffe4b7')
  box(a,5.25,-3.664,.194,.248,.018,'396c94')
  ball(a,5.25,-3.632,.115,.11,.014,['fb8c45','ffe897'][j])
 for i in range(26):box(-7+i*.58,-.08,0,.286,.08,6,'c37a48' if i%2 else 'af6843',1)
 box(-2.6,4,-3.8,1.9,2,.11,'7ad7ff')
 for i in [-1,0,1]:
  box(-2.6+i*1.87,4,-3.6,.06,2,.11,'fff5de');box(-2.6,4+i*1.95,-3.6,1.94,.06,.11,'fff5de')
 for j in range(6):cyl(-1+j*.18,3.69,-3.37,.156,2.3,.16,'ebb33d')
 for j in range(4):
  box(2.43,.48+j*1.1,-2.68,1.47,.064,.51,'8b4a32',1)
  for k in range(10):box(1.29+k*.23,.92+j*1.1,-2.55,.105,.36+.12*sin(k),.27,['8b4245','469891','e2a425','4a5077'][k%4])
 ball(1,.01,1,2.9,.033,1.54,'218eae')
 ball(1.58,.052,.86,.73,.012,.4,'174c68')
 ball(-.96,.057,0,1.96,.014,1.12,'5a3029')
 box(-.98,.93,0,1.62,.89,.83,'824528',1);box(-.98,1.86,0,1.78,.09,.96,'db8845',1)
 for j in [-1,1]:
  box(-.98+.79*j,.96,.86,.73,.73,.04,'b05a32',1);ball(-.98+j*.5,1.08,.95,.064,.064,.06,'ffb227',4)
 box(-.98,2.02,0,1.46,.08,.75,'142f46');box(-.98,2.92,-.72,1.46,.88,.04,'29bbd4')
 box(-.98,2.26,0,1.44,.16,.43,'16789f')
 for j in range(43):
  x=-1.04+sin(j*33)*1.19;z=cos(j*31)*.49
  ball(x,2.43,z,.209,.105,.15,'72b651' if j%3 else 'cbab6a')
  if j%2:box(x,2.55,z,.041,.14+.06*sin(j),.05,'ffd790')
 castle(-.62,2.45,-.03,.163)
 obj('hull',-1.24,2.54,.49,.147,.045,.067,'d22e24')
 for j in range(5):flake(-1.9+j*.45,2.55,.56,.065,j)
 for i in [-1,1]:
  box(-.98,3.78,i*.73,1.5,.033,.043,'b0edf6',4)
  box(-.98+i*1.46,3.78,0,.04,.032,.74,'b0edf6',4)
  for j in [-1,1]:box(-.98+i*1.46,2.92,j*.73,.026,.87,.026,'aeeaf6',4)
 cyl(-2.48,2.18,.8,.16,.225,.16,'ff9526');cyl(-2.48,2.43,.8,.17,.04,.17,'b43627')
 kid(1.55,2.32,.82,2.56,True)
 a,b=grip();u=E(50,52.4)
 x=2.43-3.42*u;y=.8+3.65*u
 bar((2.29-1.46*u,1.56+1.16*u,.795),(x+.46*u,y,.73+.26*u),.038,'c4d8f3')
 net(x,y,.73+.26*u,.52)
 flush()
 box(-.98,2.91,.74,1.44,.87,.012,'9eddf6',6)
 for i in [-1,1]:box(-.98+i*1.45,2.91,0,.014,.87,.72,'9ae9fd',6)
def frame(T):
 global t,portrait
 portrait=0;t=T;fb.clear(.7,.9,1)
 P['t'].value=t;P['dark'].value=.32*E(18,22)+.61*E(28,32)-.93*E(40,43)+.68*E(53,57)
 if 43<=t<52.5:
  u=E(43,46);camera(-.98+.90*u,3.3+.3*u,4.95+5.6*u,2.74-.31*u+.52*E(50,52));room()
 else:
  if t<3:camera(.15,2.09,7.45-.46*t,1.38)
  elif t<7.8:camera(.14+.15*sin(t),1.59,4.46+.5*cos(t),1.15)
  elif t<15:camera(.81,1.34+E(10,14)*1.3,6.83+E(10,14)*1.25,1.52+E(10,14)*1.47)
  elif t<18:camera(.33,1.75,3.84,1.29)
  elif t<25:camera(.26,1.49,7.33,2.75+1.31*(E(20,22)-E(22,23.5)))
  elif t<31:camera(-.11,1.84,4.47-.72*E(26,29),1.34)
  elif t<43:camera(0,1.05+E(40,43)*6,8.4+E(40,43)*2,3.73-2*E(40,43))
  elif t<55:camera(0,1.63,4.56,1.32)
  elif t<58.5:camera(0,1.25,8,3.68)
  else:camera(0,1.12,5.53-.97*E(58.5,60),2.02)
  ocean();oliver()
  if t>=55:
   y=8.6-8.65*E(55,59.65);net(0,y,0,2.23);bar((2.2,y,0),(4.3,y+6,0),.086,'d3dbeb')
 flush()
 draw();return fb.read(components=3)
if __name__=='__main__':
 if len(sys.argv)==1:
  sheet=Image.new('RGB',(900,1088))
  for j,T in enumerate([1,4,9,14,16,19,22,24,27,33,37,42,43,46,49,52,54,57,59,59.9]):
   im=Image.frombytes('RGB',(N,1920),frame(T)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
   sheet.paste(im.resize((153,272)),(j%5*153,j//5*272))
  sheet.crop((0,0,765,1088)).save('preview.jpg',quality=92)
 else:
  for j in (map(int,sys.argv[2:]) if len(sys.argv)>2 else range(6)):
   q=sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-s','1080x1920','-pix_fmt','rgb24','-r','48','-i','-','-vf','vflip','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','16',f'movie{j+1}.mp4'],stdin=sp.PIPE)
   for i in range(480):q.stdin.write(frame(j*10+i/48))
   q.stdin.close();assert q.wait()==0;print(j+1,flush=True)



