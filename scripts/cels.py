from PIL import Image,ImageDraw,ImageColor
from math import *
import random,numpy as np,sys,subprocess as sp
from functools import lru_cache
K='#13192b'; W='#fffefa'
def ease(a,b):
 u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
def tr(x,y,s):
 global X,Y,S
 X,Y,S=x,y,s
def p(x,y):return round((X+x*S)*2),round((Y+y*S)*2)
def line(a,c,w=1):d.line([p(*q) for q in a],c,max(1,round(w*S*2)),joint='curve')
def poly(a,c):d.polygon([p(*q) for q in a],c)
def el(x,y,r,h,c,o=None,w=1):d.ellipse([p(x-r,y-h),p(x+r,y+h)],c,o,max(1,round(w*S*2)))
def box(x,y,r,h,c):d.rectangle([p(x,y),p(x+r,y+h)],c)
