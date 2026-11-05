"""Check the all-n content of an iscc certificate, rather than just sample it.

The supported output language is deliberately small and fails on unknown
expressions/domains. For a tail branch its AST proves a degree and floor
period bound, so degree+1 exact values per residue prove a polynomial identity.
All finite exceptions are evaluated separately. No assumed stretching-period
theorem is used.
"""
import ast
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import argparse
import re


def check(ok,message):
    if not ok: raise ValueError(message)


def evaluate(node,n):
    if isinstance(node,ast.Expression): return evaluate(node.body,n)
    if isinstance(node,ast.Constant) and type(node.value) is int:return Q(node.value)
    if isinstance(node,ast.Name) and node.id=='n':return Q(n)
    if isinstance(node,ast.UnaryOp):
        a=evaluate(node.operand,n)
        if isinstance(node.op,ast.USub):return -a
        if isinstance(node.op,ast.UAdd):return a
    if isinstance(node,ast.BinOp):
        a,b=evaluate(node.left,n),evaluate(node.right,n)
        if isinstance(node.op,ast.Add):return a+b
        if isinstance(node.op,ast.Sub):return a-b
        if isinstance(node.op,ast.Mult):return a*b
        if isinstance(node.op,ast.Div):return a/b
        if isinstance(node.op,ast.Pow):
            check(b.denominator==1 and 0<=b<=12,'unsupported exponent')
            return a**int(b)
    if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='floor' and len(node.args)==1 and not node.keywords:
        a=evaluate(node.args[0],n);return Q(a.numerator//a.denominator)
    raise ValueError('unsupported arithmetic syntax')


def bounds(node):
    if isinstance(node,ast.Expression):return bounds(node.body)
    if isinstance(node,ast.Constant) and type(node.value) is int:return 0,1
    if isinstance(node,ast.Name) and node.id=='n':return 1,1
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,(ast.USub,ast.UAdd)):return bounds(node.operand)
    if isinstance(node,ast.BinOp):
        a,p=bounds(node.left);b,q=bounds(node.right)
        if isinstance(node.op,(ast.Add,ast.Sub)):return max(a,b),lcm(p,q)
        if isinstance(node.op,ast.Mult):return a+b,lcm(p,q)
        if isinstance(node.op,ast.Div):
            check(b==0 and q==1 and evaluate(node.right,0)!=0,'nonconstant denominator')
            return a,p
        if isinstance(node.op,ast.Pow):
            exp=evaluate(node.right,0)
            check(b==0 and q==1 and exp.denominator==1 and 0<=exp<=12,'nonconstant exponent')
            return a*int(exp),p
    if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='floor' and len(node.args)==1 and not node.keywords:
        a,p=bounds(node.args[0]);check(a<=1 and p==1,'non-affine floor argument')
        slope=evaluate(node.args[0],1)-evaluate(node.args[0],0)
        return a,slope.denominator
    raise ValueError('unsupported arithmetic syntax')


def parse(text):
    lines=[line.strip() for line in text.splitlines() if line.strip()]
    check(lines and lines[0].startswith('[n] -> {') and lines[0].endswith('}'),'missing all-n certificate')
    parts=lines[0][len('[n] -> {'):-1].split(';')
    finite={};tail=None
    for part in parts:
        if not part.strip():continue
        expression,condition=part.split(':',1)
        tree=ast.parse(expression.strip().replace('^','**'),mode='eval');degree,period=bounds(tree)
        check(degree<=6 and period in (1,2,4),'unsupported degree or period')
        condition=condition.strip()
        point=re.fullmatch(r'n = (\d+)',condition)
        if point:
            n=int(point[1]);check(n not in finite,'overlapping point branches');finite[n]=evaluate(tree,n);continue
        unbounded=re.fullmatch(r'n >= (\d+)',condition)
        even=re.fullmatch(r'\(n\) mod 2 = 0 and n >= (\d+)',condition)
        check(unbounded or even,'unsupported domain')
        check(tail is None,'multiple tail branches need an explicit extended proof')
        tail={'start':int((unbounded or even)[1]),'even':bool(even),'tree':tree,'degree':degree,'period':lcm(period,2 if even else 1)}
    check(tail is not None,'missing unbounded domain')
    check(all(0<=n<tail['start'] for n in finite),'overlapping finite and tail branches')
    return finite,tail


def expected(kind,n):
    if kind=='c3': return Q(n*n+6*n+8,8) if n%2==0 else Q(n*n-1,8)
    return Q(1+n//4) if n%2==0 else Q(0)


def verify(text,kind):
    finite,tail=parse(text)
    for n in range(tail['start']):check(finite.get(n,Q(0))==expected(kind,n),f'finite exception fails at {n}')
    period=lcm(tail['period'],2 if kind=='c3' else 4)
    degree=max(tail['degree'],2 if kind=='c3' else 1)
    for r in range(period):
        start=tail['start']+(r-tail['start'])%period
        for j in range(degree+1):
            n=start+period*j
            val=evaluate(tail['tree'],n) if not tail['even'] or n%2==0 else Q(0)
            check(val==expected(kind,n),f'tail identity fails at residue {r}, n={n}')
    return {'all_n_identity':True,'tail_start':tail['start'],'symbolically_proved_degree_bound':degree,'symbolically_proved_period_bound':period,'finite_domain_checked':list(range(tail['start']))}


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('kind',choices=['c3','b3']);ap.add_argument('certificate',type=Path);args=ap.parse_args()
    print(verify(args.certificate.read_text(),args.kind))
