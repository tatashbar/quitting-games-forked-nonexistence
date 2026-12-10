"""Periodic calendars of the routes A,C,B and A,D,B at the midpoint table (Section 4 of the paper).

Builds, in exact fractions, the closing cut (A = B = 0, chosen victim 2, other outer coordinate 29/13),
the three backward singleton arcs (each of mass 2/3) and their rows with first increment 100 * delta and
growth factor 50, delta = 1e-12. For every player and every phase it compares the honest value with never
quitting and with quitting at each date of one period from that phase (a later stop date gives the same
gain times a smaller probability of reaching it), and asserts that the largest regret is at most delta.
Writes center_calendars.json next to this file. Standard library only.
Usage: python3 check_center_calendars.py
"""
from fractions import Fraction as F
from math import prod
from itertools import product
from functools import lru_cache
import json
from pathlib import Path

M=((0,3,-1,-1),(-1,0,3,3),(3,-1,0,1),(3,-1,1,0))
F0=F(0)
R=[[F(-1)]*4]
for m in range(1,16):
    a=[j for j in range(4) if m>>j&1]
    R.append([F(M[i][a[0]]) if len(a)==1 else
              F(3,400) if i in a and len(a)==2 and M[i][next(j for j in a if j!=i)]<0
              else F(-9,200) if i in a else F(3,50) for i in range(4)])

def agg(j, later, victim):
    mass=later[victim]/(later[victim]-M[victim][j])
    v=tuple((1-mass)*z+mass*M[i][j] for i,z in enumerate(later))
    assert min(v)>=0 and v[victim]==v[j]==0
    return v,mass
def arc(j,q,delta):
    e=F0
    u=min(q,100*delta)
    rows=[]
    while e<q:
        p=[F0]*4;p[j]=u/(1-e);rows.append(p)
        e+=u
        u=min(q-e,49*e)
    assert prod(1-row[j] for row in rows)==1-q
    return rows

def payoff_terms(p,i):
    Q=B=C=F0
    for m in range(16):
        if m>>i&1:continue
        s=prod(p[j] if m>>j&1 else 1-p[j] for j in range(4) if j!=i)
        Q+=s*R[m|1<<i][i]
        if m:B+=s*R[m][i]
        else:C=s
    H=p[i]*Q+(1-p[i])*B
    S=(1-p[i])*C
    return Q,B,C,H,S
def cycle_values(rewards,surv):
    V=F0;s=F(1)
    for b,a in zip(rewards,surv):V+=s*b;s*=a
    assert s<1
    head=V/(1-s)
    out=[head]
    for b,a in zip(rewards,surv):
        assert a>0
        out.append((out[-1]-b)/a)
    assert out.pop()==head
    return out
def evaluate(rows):
    T=len(rows);errs=[]
    for i in range(4):
        q,b,c,h,s=zip(*(payoff_terms(p,i) for p in rows))
        v=cycle_values(h,s);n=cycle_values(b,c)
        for t in range(T):
            a=F(1);best=n[t]
            for j in range(t,t+T):
                k=j%T
                best=max(best,n[t]+a*(q[k]-n[k]))
                a*=c[k]
            errs.append(best-v[t])
    return max(errs)
result={}
delta=F(1,10**12)
for j,name in [(2,'ACB'),(3,'ADB')]:
    k=5-j
    end=[F0,F0,F0,F0];end[j]=F(2);end[k]=F(29,13)
    end=tuple(end)
    a,qB=agg(1,end,j)
    b,qJ=agg(j,a,0)
    c,qA=agg(0,b,1)
    assert c==end and qA==qJ==qB==F(2,3)
    rows=arc(0,qA,delta)+arc(j,qJ,delta)+arc(1,qB,delta)
    z=evaluate(rows)
    assert z<=delta
    print(f'{name}: {len(rows)} dates; exact regret {z}, at most 1e-12')
    result[name]={'hazards':[[str(x) for x in p] for p in rows], 'max_regret':str(z)}
out={'normalization':'each own singleton is zero','payoffs':[[str(x) for x in row] for row in R],'calendars':result}
Path(__file__).with_name('center_calendars.json').write_text(json.dumps(out,indent=2)+'\n')
