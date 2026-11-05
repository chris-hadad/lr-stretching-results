"""Exact source-function closure; no old roster execution or private file input."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from pathlib import Path

from fractions import Fraction as F

from collections import defaultdict,Counter

import hashlib,json,time,argparse

import networkx as nx

def mul(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def transpose(A):return list(map(list,zip(*A)))

def inv(A):
 n=len(A);B=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
 for j in range(n):
  k=next(k for k in range(j,n) if B[k][j]);B[j],B[k]=B[k],B[j]
  v=B[j][j];B[j]=[x/v for x in B[j]]
  for k in range(n):
   if k!=j:
    v=B[k][j];B[k]=[a-v*b for a,b in zip(B[k],B[j])]
 return [row[n:] for row in B]

def lattice_inverse(N):
 n=len(N);A=[list(row) for row in N];B=[[int(i==j) for j in range(n)] for i in range(n)]
 for j in range(7):
  k=next(k for k in range(j,n) if A[k][j]);A[j],A[k]=A[k],A[j];B[j],B[k]=B[k],B[j]
  for k in range(j+1,n):
   while A[k][j]:
    q=A[k][j]//A[j][j];A[k]=[a-q*b for a,b in zip(A[k],A[j])];B[k]=[a-q*b for a,b in zip(B[k],B[j])]
    if A[k][j]:A[j],A[k]=A[k],A[j];B[j],B[k]=B[k],B[j]
  if A[j][j]<0:A[j]=[-x for x in A[j]];B[j]=[-x for x in B[j]]
 index=1
 for j in range(7):index*=A[j][j]
 if index!=1:return index,None
 for j in reversed(range(7)):
  for k in range(j):
   q=A[k][j];A[k]=[a-q*b for a,b in zip(A[k],A[j])];B[k]=[a-q*b for a,b in zip(B[k],B[j])]
 L=B[:7];assert mul(L,N)==[[int(i==j) for j in range(7)] for i in range(7)]
 return index,L

def describe(record):
 started=time.monotonic();N=[x['normal'] for x in record['reduction']['reduced_primitive_normal_bindings']]
 Q=mul(transpose(N),N);P=mul(mul(N,inv(Q)),transpose(N));index,L=lattice_inverse(N)
 signatures=[(str(P[i][i]),tuple(sorted(str(v) for v in P[i]))) for i in range(len(N))]
 sig=hashlib.sha256(repr(sorted(signatures)).encode()).hexdigest()
 G=nx.Graph()
 for i,s in enumerate(signatures):G.add_node(i,color=s)
 for i in range(len(N)):
  for j in range(i):G.add_edge(i,j,color=str(P[i][j]))
 return {'mask':record['source_chart']['mask'],'N':N,'P':P,'index':index,'L':L,'G':G,'signature':sig,'seconds':time.monotonic()-started}

def witness(a,b,mapping):
 assert a['L'] is not None and b['L'] is not None
 M=[b['N'][mapping[i]] for i in range(len(a['N']))]
 U=mul(a['L'],M)
 assert mul(a['N'],U)==M
 Ui=inv(U)
 assert all(x.denominator==1 for row in Ui for x in row)
 Ui=[[int(x) for x in row] for row in Ui]
 assert mul(U,Ui)==[[int(i==j) for j in range(7)] for i in range(7)]
 return {'source_mask':a['mask'],'target_mask':b['mask'],'normal_permutation':[mapping[i] for i in range(len(a['N']))],'U':U,'inverse_U':Ui,'source_metric':mul(transpose(Ui),Ui),'identity':'n_source U = n_target; z_source = U z_target; G_source = U^{-T} U^{-1}','all_normal_and_both_lattice_checks':True}
