#!/usr/bin/env python3
"""Exact-rational poloidal/toroidal spherical-harmonic NS-35 dipole checks."""
from fractions import Fraction as F
X=[(1,0,0),(0,1,0),(0,0,1)]
def clean(p): return {k:F(v) for k,v in p.items() if v}
def add(a,b):
 c=dict(a)
 for k,v in b.items(): c[k]=c.get(k,F(0))+v
 return clean(c)
def neg(a): return {k:-v for k,v in a.items()}
def sub(a,b): return add(a,neg(b))
def scale(a,c): return clean({k:F(c)*v for k,v in a.items()})
def mul(a,b):
 c={}
 for ka,va in a.items():
  for kb,vb in b.items():
   k=tuple(ka[i]+kb[i] for i in range(3)); c[k]=c.get(k,F(0))+va*vb
 return clean(c)
def deriv(a,i):
 o={}
 for k,v in a.items():
  if k[i]:
   j=list(k); n=j[i]; j[i]-=1; o[tuple(j)]=v*n
 return clean(o)
def odd_df(n):
 r=1
 while n>0: r*=n; n-=2
 return r
def avg(a):
 out=F(0)
 for k,v in a.items():
  if any(n%2 for n in k): continue
  aa,bb,cc=(n//2 for n in k); s=aa+bb+cc
  out+=v*F(odd_df(2*aa-1)*odd_df(2*bb-1)*odd_df(2*cc-1),odd_df(2*s+1))
 return out
def mono(a,b,c,coef=1): return {(a,b,c):F(coef)}
def dot(a,b): return add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]))
def vs(v,s): return [mul(q,s) for q in v]
def va(a,b): return [add(a[i],b[i]) for i in range(3)]
def vv(a,b): return [sub(a[i],b[i]) for i in range(3)]
def cross(a,b):
 return [sub(mul(a[1],b[2]),mul(a[2],b[1])),
         sub(mul(a[2],b[0]),mul(a[0],b[2])),
         sub(mul(a[0],b[1]),mul(a[1],b[0]))]
def lap(a): return add(add(deriv(deriv(a,0),0),deriv(deriv(a,1),1)),deriv(deriv(a,2),2))
def harmonic(H,l,label):
 assert lap(H)=={},(label,"non-harmonic")
 e=add(add(mul(mono(1,0,0),deriv(H,0)),mul(mono(0,1,0),deriv(H,1))),mul(mono(0,0,1),deriv(H,2)))
 assert sub(e,scale(H,l))=={},(label,"wrong degree")

def check(poloidal,toroidal,label):
 omega=[mono(*q) for q in X]; A={}
 B=[{}, {}, {}]; gradSA=[{}, {}, {}]
 for H,l in poloidal:
  harmonic(H,l,label); lam=l*(l+1); A=add(A,scale(H,lam))
  gs=[sub(deriv(H,i),mul(scale(H,l),omega[i])) for i in range(3)]
  for i in range(3):
   B[i]=add(B[i],gs[i]); gradSA[i]=add(gradSA[i],scale(gs[i],lam))
 for H,l in toroidal:
  harmonic(H,l,label)
  gs=[sub(deriv(H,i),mul(scale(H,l),omega[i])) for i in range(3)]
  # Toroidal vector spherical harmonic T=omega cross grad_S chi; div_S T=0.
  B=va(B,cross(omega,gs))
 assert avg(dot(B,omega))==0,(label,"tangency")
 B2=dot(B,B); Cr=add(add(neg(mul(A,A)),dot(B,gradSA)),neg(B2))
 V=va(vs(omega,A),B)
 boundary=[sub(mul(Cr,omega[i]),mul(A,V[i])) for i in range(3)]
 M=tuple(avg(q) for q in boundary)
 reduced=tuple(-avg(add(mul(omega[i],add(mul(A,A),B2)),scale(mul(A,B[i]),2))) for i in range(3))
 assert M==reduced,(label,M,reduced)
 directional=[]
 for i in range(3):
  directional.append(add(add(mul(B[0],deriv(B[i],0)),mul(B[1],deriv(B[i],1))),mul(B[2],deriv(B[i],2))))
 radial=dot(omega,directional); CT=vv(directional,vs(omega,radial))
 mean=tuple(avg(add(mul(Cr,omega[i]),CT[i])) for i in range(3))
 assert mean==(F(0),F(0),F(0)),(label,mean)
 print(f"{label}: dipole={M}; convective_mean={mean}")
 return any(M)

def main():
 x,y,z=mono(1,0,0),mono(0,1,0),mono(0,0,1)
 xy,xz,yz=mul(x,y),mul(x,z),mul(y,z)
 h2=sub(mul(x,x),mul(y,y)); h3=mul(mul(x,y),z)
 cases=[
  ([(x,1),(xy,2)],[],"P:x+xy"),
  ([(y,1),(xz,2)],[],"P:y+xz"),
  ([(z,1),(yz,2)],[],"P:z+yz"),
  ([(x,1),(h2,2)],[],"P:x+x2-y2"),
  ([(xy,2),(h3,3)],[],"P:xy+xyz"),
  ([(x,1),(xy,2),(h3,3)],[],"P:x+xy+xyz"),
  ([(x,1)],[(xy,2)],"P:x T:xy"),
  ([(y,1),(h2,2)],[(xz,2)],"P:y+h2 T:xz"),
  ([(z,1),(xy,2)],[(h3,3)],"P:z+xy T:xyz"),
  ([(x,1),(h3,3)],[(yz,2)],"P:x+xyz T:yz"),
  ([(xy,2)],[(xz,2),(h3,3)],"P:xy T:xz+xyz"),
  ([(x,1),(yz,2)],[(h2,2),(h3,3)],"P:x+yz T:h2+h3")]
 nonzero=0
 for p,t,label in cases: nonzero+=int(check(p,t,label))
 assert nonzero>0
 print(f"PASS: {len(cases)} exact mixed poloidal/toroidal profiles; {nonzero} nonzero dipoles")
if __name__=="__main__": main()
