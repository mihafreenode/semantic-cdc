# SPDX-License-Identifier: Apache-2.0
"""Pure bounded expression models. No access to expected values during prediction."""
import ast, math, operator as op
from fractions import Fraction as F
from functools import lru_cache
ops={ast.Add:op.add,ast.Sub:op.sub,ast.Mult:op.mul,ast.Div:op.truediv,ast.FloorDiv:op.floordiv,ast.Mod:op.mod,
     ast.Eq:op.eq,ast.NotEq:op.ne,ast.Lt:op.lt,ast.Gt:op.gt,ast.LtE:op.le,ast.GtE:op.ge}
fn=dict(abs=abs,min=min,max=max,I=int,R=lambda x:math.floor(x+F(1,2)),floor=math.floor,ceil=math.ceil)
@lru_cache(1024)
def parse(s):
    assert isinstance(s,str) and len(s)<=500
    t=ast.parse(s.strip(),mode='eval').body
    assert len(list(ast.walk(t)))<=200
    return t
def calc(s,env):
    def go(t):
        v=run(t)
        if v is None:return None
        v=F(v)
        assert v.numerator.bit_length()+v.denominator.bit_length()<512
        return v
    def run(t):
        if isinstance(t,ast.Name):return env[t.id]
        if isinstance(t,ast.Constant) and (type(t.value)==int or t.value is None):return t.value
        if isinstance(t,ast.UnaryOp) and isinstance(t.op,ast.USub):return -go(t.operand)
        if isinstance(t,ast.BinOp):return ops[type(t.op)](go(t.left),go(t.right))
        if isinstance(t,ast.IfExp):return go(t.body if go(t.test) else t.orelse)
        if isinstance(t,ast.BoolOp):return (all if isinstance(t.op,ast.And) else any)(go(x) for x in t.values)
        if isinstance(t,ast.Compare):
            a=go(t.left)
            for o,b in zip(t.ops,t.comparators):
                b=go(b)
                if not ops[type(o)](a,b):return False
                a=b
            return True
        if isinstance(t,ast.Call) and isinstance(t.func,ast.Name) and not t.keywords:return fn[t.func.id](*(go(x) for x in t.args))
        raise ValueError('syntax')
    return go(parse(s)) if s is not None else None
def predict(rule,x):
    if 'lines' in x:
        assert len(rule)==2
        env=dict(A=0,B=0,K=len(x['lines']))
        terms=[]
        for k,q,u,d in x['lines']:
            n=F(q*u*(100-d),100)
            env[k]+=n
            terms.append(calc(rule[0],dict(q=q,u=u,d=d,n=n,a=int(k=='A'))))
        N=env['A']+env['B']
        T=None if None in terms else sum(terms)
        h=calc(rule[1],dict(env,N=N,T=T))
        out=[N,h,None if h is None else N+h]
    else:
        assert len(rule)==9
        out=[calc(s,dict(zip('QpFr',x['inputs']+[6]))) for s in rule]
    return [None if v is None else int(v) if int(v)==v else str(v) for v in out]
def compare(rule,data,old=None):
    seen={};diff=[];bad=[];missing=[];fixed=[];broken=[];lost=[]
    for key,x in data.items():
        y=predict(rule,x)
        z=predict(old,x) if old else y
        seen[key]=y
        for i,t in enumerate(x.get('header',x.get('observed'))):
            if t is None:continue
            k=[key,i+1]
            if y[i]!=z[i]:diff.append(k)
            if y[i] is None:missing.append(k)
            elif y[i]!=t:bad.append(k+[y[i],t])
            if z[i]!=None and y[i]==None:lost.append(k)
            if z[i]==t and y[i]!=t:broken.append(k)
            if z[i]!=None and z[i]!=t and y[i]==t:fixed.append(k)
    return dict(predictions=seen,wrong=bad,abstain=missing,changed=diff,repaired=fixed,regressed=broken,withdrawn=lost)
