# Programs for the paper on forked quitting games

This folder contains the programs for the finite computations stated in the paper "Exact Nonexistence and
Logarithmic Periods in Forked Quitting Games". The theorems rest on the written proofs; the programs check
the stated examples at the central payoff table. The output of each program, as printed by the command given
below, is in the subfolder `outputs`, in the file `outputs/<name>.txt`; the first line of each output file is
the command.

## Requirements and how to run

- Python 3.11.0 was used for the saved outputs; any Python 3.8 or later should do. All three programs use only
  the standard library (`fractions`, `itertools`, `math`, `functools`, `json`, `pathlib`, `sys`).
- Run every command from this folder. The arithmetic is exact throughout: every payoff, hazard, value and
  regret is a Python `Fraction`, and every test is an exact comparison.
- The times below are those of one core of a personal computer. No program prints its run time.
- The labels A, B, C, D are the players 0, 1, 2, 3 of the programs. A route is named by its actors in
  chronological order: `ACB` is the route with actors A, C, B and `ADB` the route with actors A, D, B.

## check_center_calendars.py

The program builds the two periodic ordinary calendars of 21 dates each, one for each closing route, at the
midpoint table of Section 3 (central singleton rewards of Section 3, adverse pair payoff 3/400, other co-quitter payoff -9/200,
passive payoff 3/50 when two or more others quit, Never payoff -1, each own singleton payoff 0). It starts
from the cut with A = B = 0, value 2 for the chosen victim and 29/13 for the other outer player, applies the
three backward singleton arcs, and asserts that each arc has mass 2/3 and that the cycle closes exactly. Each
arc is split into rows with first increment 100 delta and later increments min(q - e, 49 e), delta = 1e-12,
which gives seven rows per arc. For every player and every starting phase it computes the honest value, the
value of never quitting, and the value of quitting at each date of one full period from that phase; a later
stop date gives the same gain times a smaller probability of reaching it, so these cases cover all
deterministic deviations. It supports the statement at the end of Section 4 that, for epsilon = 1e-12, the periodic
profiles at the midpoint table have 21 dates on each route and regret 3/(4 10^12), and the values 2, 29/13
and 2/3 of Proposition 4.3. The program also writes the data file `center_calendars.json` (the normalized payoff
table by coalition index, the hazards of each calendar and its largest regret). Command:
`python3 check_center_calendars.py`. Expected last line: `ADB: 21 dates; exact regret 3/4000000000000, at
most 1e-12`. Run time: 0.8 s.

## check_zero_tie_patterns.py

For 3 to 6 players of the forked class of Section 3, at the central singleton table, the program sets each
adverse pair payoff either to 0 or to the midpoint 3/400 and runs through all such patterns. For every
pattern and every route A, C_j, B it plays the closing three-row cycle (one row per arc, quit probability
2/3) and checks at each row that the actor's value is zero and that no other player gains by quitting. It
asserts that a route passes exactly when its three adverse pair payoffs (B against A, A against C_j and C_j
against B) are zero, and that 4^(n-2) - 3^(n-2) patterns have a passing route. It supports, at the central
table and for these patterns, the sufficiency part of Theorem 4, proved in Section 7 (an exact
equilibrium of period three when the condition holds). The statement that no exact equilibrium exists otherwise,
and the classification for all adverse pair payoffs in [0, .01], rest on the written argument and not on
this enumeration. Command: `python3 check_zero_tie_patterns.py`. Expected last line: `6 players: 175/512
binary tie patterns have an exact closing route`. Run time: 1.8 s.

## check_regret_independently.py

The program is a second computation of the regret of the two calendars, with a different method. It reads
the hazards from `center_calendars.json`, types in the midpoint table from Section 3 of the paper, and
first checks that the payoff table of the file equals it. For every route, player and starting phase it sums
the absorption probabilities date by date over three periods and closes the infinite tail with the exact
geometric factor of the periodic profile; it does this for honest play, for never quitting and for every
deterministic stop date within three periods. It confirms the regret 3/(4 10^12) of Section 4 on both routes.
Command: `python3 check_regret_independently.py` (an optional argument gives the path of the data file).
Expected last line: `PASS`. Run time: 11.5 s.

## Data file

- `center_calendars.json`: written by `check_center_calendars.py`; keys `normalization`, `payoffs` (16 rows
  indexed by the coalition index s = sum of 2^i over the quitting players i, row 0 for Never), `calendars`
  (for `ACB` and `ADB`: `hazards`, one row of four quit probabilities per date, and `max_regret`).
