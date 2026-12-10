# Second computation of the regret of the two periodic calendars of center_calendars.json, at the
# midpoint table of Section 3 of the paper, typed in here from the paper (not read from the file).
# For every route, player and starting phase it computes, in exact fractions, the value of honest play,
# the value of never quitting, and the value of every deterministic stop date within PERIODS periods,
# by summing the absorption probabilities date by date over PERIODS periods and closing the infinite
# tail with the exact geometric factor of the periodic profile.
# Usage: python3 check_regret_independently.py [center_calendars.json]
import json, sys
from fractions import Fraction as F
from itertools import combinations

PERIODS = 3
PLAYERS = "ABCD"
# singleton table M_*: MSTAR[i][j] is the payoff of recipient i when j alone quits (own solo = 0)
MSTAR = [[0, 3, -1, -1], [-1, 0, 3, 3], [3, -1, 0, 1], [3, -1, 1, 0]]
ADVERSE_PAIR = (F(5, 1000) + F(10, 1000)) / 2      # co-quitter i with j adverse to i: [.005, .01]
OTHER_COQUIT = (F(-5, 100) + F(-4, 100)) / 2       # any other co-quitter: [-.05, -.04]
PASSIVE_MULTI = (F(2, 100) + F(10, 100)) / 2       # i continues, two or more others quit: [.02, .10]
NEVER = (F(-101, 100) + F(-99, 100)) / 2           # nobody ever quits: [-1.01, -.99]


def reward(S, i):
    """Normalized payoff of player i when exactly the players in the set S quit."""
    S = frozenset(S)
    if not S:
        return NEVER
    if len(S) == 1:
        (j,) = S
        return F(MSTAR[i][j])
    if i in S:
        if len(S) == 2:
            (j,) = S - {i}
            if MSTAR[i][j] < 0:
                return ADVERSE_PAIR
        return OTHER_COQUIT
    return PASSIVE_MULTI


def one_date(p, i, quit_i):
    """(probability of absorption, expected absorbed payoff, survival) of player i at a date with
    hazards p, if player i quits (quit_i True) or continues (False) for sure at that date."""
    others = [k for k in range(4) if k != i]
    absorbed = F(0)
    stop = F(0)
    for r in range(len(others) + 1):
        for S in combinations(others, r):
            pr = F(1)
            for k in others:
                pr *= p[k] if k in S else 1 - p[k]
            coalition = set(S) | ({i} if quit_i else set())
            if coalition:
                absorbed += pr * reward(coalition, i)
                stop += pr
    return stop, absorbed, 1 - stop


def honest_date(p, i):
    sq, aq, _ = one_date(p, i, True)
    sc, ac, uc = one_date(p, i, False)
    return p[i] * aq + (1 - p[i]) * ac, p[i] * 0 + (1 - p[i]) * uc


def regrets(rows):
    T = len(rows)
    worst = F(0)
    worst_at = None
    for i in range(4):
        for t in range(T):
            order = [rows[(t + d) % T] for d in range(PERIODS * T)]
            # honest play: sum over PERIODS periods, then geometric closing of the tail
            acc, reach = F(0), F(1)
            for p in order:
                a, s = honest_date(p, i)
                acc += reach * a
                reach *= s
            honest = acc / (1 - reach)
            # never quitting: same summation with player i continuing at every date
            acc_c, reach_c = F(0), F(1)
            prefix = []  # (accumulated payoff, reach) before each date, player i continuing
            for p in order:
                prefix.append((acc_c, reach_c))
                _, a, s = one_date(p, i, False)
                acc_c += reach_c * a
                reach_c *= s
            never = acc_c / (1 - reach_c)
            # stop dates d = 0 .. PERIODS*T-1 after the start: continue before d, quit at d
            best = never
            for d, p in enumerate(order):
                acc_d, reach_d = prefix[d]
                _, a, _ = one_date(p, i, True)
                best = max(best, acc_d + reach_d * a)
            r = best - honest
            if r > worst:
                worst, worst_at = r, (PLAYERS[i], t)
    return worst, worst_at


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "center_calendars.json"
    data = json.load(open(path, encoding="utf-8"))
    # the table stored in the file must equal the table typed in from the paper
    for m, row in enumerate(data["payoffs"]):
        S = [k for k in range(4) if m >> k & 1]
        assert [F(x) for x in row] == [reward(S, i) for i in range(4)], m
    print("payoff table of the file equals the midpoint table of Section 3: 16 rows")
    target = F(3, 4 * 10**12)
    ok = True
    for name, cal in data["calendars"].items():
        rows = [[F(x) for x in r] for r in cal["hazards"]]
        z, at = regrets(rows)
        same = z == target == F(cal["max_regret"])
        ok &= same
        print(f"{name}: {len(rows)} dates; stop dates tested over {PERIODS} periods and never; "
              f"largest regret {z} (first attained by player {at[0]} at phase {at[1]}); "
              f"equals 3/4000000000000 and the value in the file: {same}")
    print("PASS" if ok else "FAIL")


main()
