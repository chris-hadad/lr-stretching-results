"""Small independent sparse rational polynomial ring for three formal variables."""
if not __debug__:
    raise SystemExit('Run without -O: exact verification requires assertions.')

from fractions import Fraction
from math import factorial

DIM = 3
ZERO_EXP = (0,0,0)


class Poly:
    def __init__(self,terms=None):
        self.terms={tuple(e):Fraction(c) for e,c in (terms or {}).items() if c}
        assert all(len(e)==DIM and all(type(n) is int and n>=0 for n in e) for e in self.terms)

    @staticmethod
    def constant(value):
        return Poly({ZERO_EXP:Fraction(value)}) if value else Poly()

    @staticmethod
    def variable(index):
        e=list(ZERO_EXP);e[index]=1
        return Poly({tuple(e):Fraction(1)})

    @staticmethod
    def coerce(other):
        return other if isinstance(other,Poly) else Poly.constant(other)

    def __add__(self,other):
        other=self.coerce(other);out=dict(self.terms)
        for e,c in other.terms.items():out[e]=out.get(e,Fraction(0))+c
        return Poly(out)
    __radd__=__add__

    def __neg__(self):return Poly({e:-c for e,c in self.terms.items()})
    def __sub__(self,other):return self+-self.coerce(other)
    def __rsub__(self,other):return self.coerce(other)+-self

    def __mul__(self,other):
        other=self.coerce(other);out={}
        for a,c in self.terms.items():
            for b,d in other.terms.items():
                e=tuple(x+y for x,y in zip(a,b))
                out[e]=out.get(e,Fraction(0))+c*d
        return Poly(out)
    __rmul__=__mul__

    def __truediv__(self,other):
        assert isinstance(other,(int,Fraction)) and other!=0
        return self*Fraction(1,other)

    def __pow__(self,power):
        assert type(power) is int and power>=0
        out=Poly.constant(1);base=self
        while power:
            if power&1:out=out*base
            base=base*base;power//=2
        return out

    def __eq__(self,other):return self.terms==self.coerce(other).terms
    def __bool__(self):return bool(self.terms)

    def coefficient(self,index,degree):
        out={}
        for e,c in self.terms.items():
            if e[index]==degree:
                a=list(e);a[index]=0;out[tuple(a)]=c
        return Poly(out)

    def degree(self,index):return max((e[index] for e in self.terms),default=-1)

    def substitute(self,replacements):
        replacements=[self.coerce(p) for p in replacements]
        assert len(replacements)==DIM
        out=Poly()
        cache={(i,0):Poly.constant(1) for i in range(DIM)}
        for e,c in self.terms.items():
            term=Poly.constant(c)
            for i,n in enumerate(e):
                if (i,n) not in cache:cache[i,n]=replacements[i]**n
                term=term*cache[i,n]
            out=out+term
        return out

    def evaluate(self,values):
        assert len(values)==DIM
        out=Fraction(0)
        for e,c in self.terms.items():
            for value,n in zip(values,e):c*=Fraction(value)**n
            out+=c
        return out

    def nonnegative(self):return all(c>=0 for c in self.terms.values())

    def dump(self):
        return dict(variables=['x_or_m','y_or_q','S_or_v'],terms=[dict(powers=list(e),coefficient=str(c)) for e,c in sorted(self.terms.items())],zero=not bool(self),degrees=[self.degree(i) for i in range(DIM)])


X,Y,Z=[Poly.variable(i) for i in range(DIM)]


def product(items):
    out=Poly.constant(1)
    for value in items:out=out*value
    return out


def rising(value,count):return product(value+i for i in range(count))
def falling(value,count):return product(value-i for i in range(count))
def choose_polynomial(value,count):return falling(value,count)/factorial(count)


def exact_univariate_quotient(value,divisor,index=0):
    value=Poly.coerce(value);divisor=Poly.coerce(divisor)
    assert divisor and all(all(n==0 for j,n in enumerate(e) if j!=index) for e in value.terms)
    assert all(all(n==0 for j,n in enumerate(e) if j!=index) for e in divisor.terms)
    degree=divisor.degree(index)
    leading=next(c for e,c in divisor.terms.items() if e[index]==degree)
    quotient=Poly()
    while value and value.degree(index)>=degree:
        top=value.degree(index)
        coefficient=next(c for e,c in value.terms.items() if e[index]==top)
        e=[0]*DIM;e[index]=top-degree
        term=Poly({tuple(e):coefficient/leading})
        quotient=quotient+term;value=value-term*divisor
    assert not value, ('Nonzero exact-division remainder',value.dump())
    return quotient


def self_check():
    assert (X+Y)*(X-Y)==X**2-Y**2
    assert ((X-3)**2).substitute([X+3,Y,Z])==X**2
    assert exact_univariate_quotient((X+1)*(X+2)*(X+3),X+2)==(X+1)*(X+3)
    assert choose_polynomial(X,3).evaluate([5,0,0])==10
    assert (X+Z/2).coefficient(2,1)==Fraction(1,2)
