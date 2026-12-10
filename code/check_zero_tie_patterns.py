"""Zero-tie patterns of the forked class at the central table, for 3 to 6 players (Sections 3 and 7).

Each adverse pair payoff is either 0 or the midpoint 3/400. For every such pattern and every route
A, C_j, B the program plays the closing three-row cycle (one row per arc, quit probability 2/3) and
checks, in exact fractions, that at each row the actor ends at value zero (so it is indifferent) and
that no other player gains by quitting at that row. It asserts that a route passes
exactly when the three adverse pair payoffs of that route are zero, and that the number of patterns
with a passing route is 4^(n-2) - 3^(n-2). The classification for all payoffs in [0, .01] rests on the
written argument, not on this finite enumeration. Standard library only.
Usage: python3 check_zero_tie_patterns.py
"""
from fractions import Fraction as F
from itertools import product

for n in range(3,7):
    A,B=0,1
    codes=[(B,A)]+[(A,j) for j in range(2,n)]+[(j,B) for j in range(2,n)]
    def M(i,j):
        if i==j:return F(0)
        if j==A:return F(-1 if i==B else 3)
        if j==B:return F(3 if i==A else -1)
        return F(-1 if i==A else 3 if i==B else 1)
    def test(j,ties):
        x=[F(29,13)]*n
        x[A]=x[B]=F(0);x[j]=F(2)
        v=tuple(x)
        holds=True
        for actor,victim in [(B,j),(j,A),(A,B)]:
            q=v[victim]/(v[victim]-M(victim,actor))
            assert q==F(2,3)
            next_v=tuple((1-q)*v[i]+q*M(i,actor) for i in range(n))
            assert min(next_v)>=0 and next_v[actor]==next_v[victim]==0
            for i in range(n):
                if i!=actor:
                    tie=ties.get((i,actor),F(-9,200))
                    holds &= next_v[i]>=q*tie
            v=next_v
        assert v==tuple(x)
        return holds
    n_exact=0
    for bits in product((0,1),repeat=len(codes)):
        ties=dict(zip(codes,(F(3,400)*b for b in bits)))
        selected=[j for j in range(2,n) if test(j,ties)]
        expected=[j for j in range(2,n) if ties[(B,A)]==ties[(A,j)]==ties[(j,B)]==0]
        assert selected==expected
        n_exact+=bool(selected)
    total=2**len(codes)
    assert n_exact==4**(n-2)-3**(n-2)
    print(f'{n} players: {n_exact}/{total} binary tie patterns have an exact closing route')
