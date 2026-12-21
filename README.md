# Exact Nonexistence and Logarithmic Periods in Forked Quitting Games

Tohid Atashbar. Version v1.0, 10 December 2026. Not yet peer reviewed.

Archived on Zenodo: https://doi.org/10.5281/zenodo.25072200 (all versions). Version 1.0: https://doi.org/10.5281/zenodo.25072201 .

Series. This paper is Part 5 of a series on undiscounted quitting games. Part 1:
[A Finite Certificate for Exact-Equilibrium Nonexistence in Cyclic Quitting Games](https://github.com/tatashbar/quitting-games-nonexistence-certificate),
doi:10.5281/zenodo.25037246. Part 2:
[Logarithmic-Period Approximation in Tournament Quitting Games](https://github.com/tatashbar/tournament-quitting-games-logarithmic-period),
doi:10.5281/zenodo.25039623. Part 3:
[Game 201/2: Exact Nonexistence and the Unattained Zero-Regret Infimum](https://github.com/tatashbar/quitting-game-201-2-exact-nonexistence),
doi:10.5281/zenodo.25059070. Part 4:
[Robust Nonattainment of Nash Equilibrium in a Four-Player Quitting Game](https://github.com/tatashbar/quitting-game-robust-nonattainment),
doi:10.5281/zenodo.25067942. Part 6:
[Public-State Complexity of Targeted Equilibria in Quitting Games](https://github.com/tatashbar/quitting-games-public-state-complexity),
doi:10.5281/zenodo.25077892. Part 7:
[Private Memory Tradeoffs in Quitting Games](https://github.com/tatashbar/quitting-games-private-memory),
doi:10.5281/zenodo.25078036. Part 8:
[The Rank Boundary for Periodic Equilibrium in Quitting Games](https://github.com/tatashbar/quitting-games-rank-boundary),
doi:10.5281/zenodo.25080276. Part 9:
[Joint Quitting in Approximate Equilibria of Quitting Games](https://github.com/tatashbar/quitting-games-joint-quitting),
doi:10.5281/zenodo.25080673. Part 10:
[Exact Equilibrium and Infinite Clocks in Three-Player Quitting Games](https://github.com/tatashbar/quitting-games-infinite-clocks),
doi:10.5281/zenodo.25102385. Part 11:
[The Cost of Restricting Who Can Quit Together](https://github.com/tatashbar/quitting-games-restricted-supports),
doi:10.5281/zenodo.25181579. Further parts are in preparation. Each part can be read on its own. The current
list of parts, with a link to the repository of each (paper, programs and saved outputs), is at
https://github.com/tatashbar/tatashbar/blob/main/REPOSITORIES.md (section Quitting games).


## What this is

A paper (`paper/forked.pdf`, with its LaTeX source `paper/forked.tex`) and three programs that check its
examples, with their saved outputs.

- `paper/`: the paper and its source.
- `code/`: the three programs in Python, the data file `center_calendars.json`, and `README.md`, which describes
  every program.
- `code/outputs/`: the saved output of each program, in the file `<name of the program>.txt`.

## Summary

In an undiscounted quitting game each player chooses at every date whether to continue or to quit, and the game
ends as soon as somebody quits. Solan (2001) showed that a three-player game of this kind can have no exact Nash
equilibrium although it has approximate equilibria of every precision (Solan 1999). Parts 1 and 2 of this series
treat games in which the players are arranged in a cycle or a tournament: of every two players, one loses and
the other gains when the opponent quits alone. This paper studies a class of games with n players, n at least 3,
called A, B and C_1, ..., C_(n-2), in which this arrangement fails for n at least 4. When A quits alone, B loses;
when a player C_j quits alone, A loses; and when B quits alone, all the players C_1, ..., C_(n-2) lose, so the
harm that leaves B is forked. Two players C_j and C_k both gain when the other quits alone. The class is a box
of payoff tables: each payoff may vary independently in an interval, and the box has nonempty interior. For four
players it contains every game whose 64 payoffs are within 1/800 of those of one explicit table.

The paper proves four statements.

1. No game of the class has an exact Nash equilibrium in independent strategies. The proof covers all
   strategies and assumes neither stationarity nor periodicity. For three players this statement is contained
   in Part 1; for four or more players the conditions of Part 1 do not hold.
2. For every game of the class, every route A, C_j, B and every epsilon between 0 and 1 there is a periodic
   profile with period at most 3 + 3 log_50(1/epsilon) whose regret is at most epsilon at every phase. This
   statement is not new: the profiles are the balanced three-block profiles of Part 2. The paper gives a
   self-contained proof.
3. There are constants epsilon_0 > 0 and c > 0, depending only on n, such that every profile whose quit
   probabilities are periodic from the initial date with period m, and whose regret at the initial date is at
   most epsilon, with epsilon at most epsilon_0, has m at least c log(1/epsilon). Part 2 has a bound of this kind
   only inside its family of balanced three-block profiles.
4. If the small positive rewards for quitting together with a player who harms you are allowed to be zero, a
   game has an exact equilibrium if and only if three of these rewards are zero along a cycle B, A, C_j. In that
   case there is an equilibrium of period three, and no periodic equilibrium has a smaller period.

Together: on the class the infimum of the regret over all profiles is zero and is not attained, and the least
period of a periodic profile with regret at most epsilon is of order log(1/epsilon).

## What is not claimed

- No game outside the class is classified, and the intervals of the class are not claimed to be the largest
  possible.
- No positive lower bound on the regret is claimed; the infimum of the regret is zero.
- The lower bound on the period is proved for profiles with periodic quit probabilities (and for profiles that
  are periodic from a later date, with the earlier dates counted), and only for epsilon below a threshold. Its
  constants are not explicit: they depend on numbers that come from compactness arguments and are not evaluated,
  and they depend on n.
- The approximation statement (statement 2) and the existence of approximate equilibria are not the
  contribution.
- The programs check the examples at the midpoint table of the class and one direction of statement 4 for
  finitely many patterns. The theorems rest on the written proofs, which contain no computer-assisted step.
- The results concern exact equilibria and regret in independent strategies, without correlation and without
  public signals.
- The results have not yet been peer reviewed.

## Relation to earlier work

Part 1 of the series proves, under conditions on the table, the absence of exact equilibrium for three-player cyclic tables and for tables
arranged in a tournament. Its tournament proof shows that a negative value must grow from date to date, and the
proof of statement 1 extends this argument to the forked tables, which are not tournaments for four or more
players. Part 2 constructs the periodic profiles of statement 2 for games with a suitable triangle of players.

Earlier public notes in the repository elazarg/UniformEquilibrium of E. Gershuni (folder math/exports) are
related. A note of 23 October 2026 (commit 5ecc8b8) states that a four-player quitting game has a uniform-equilibrium
payoff whenever no two players harm each other, and its Section 7 treats a four-player pattern of signs which,
after renaming the players, is the pattern of the four-player tables of this paper. So the existence of
approximate equilibria of these four-player games was stated in that note. The note has no statement on
periods, on the absence of exact equilibrium or on lower bounds. Two notes of 18 November 2026 (commits fc597a1
and cead5ed) state a finite test for four-player paths in continuous time along which only single players quit, and, for a four-player
table with another pattern of signs and tables near it, the absence of exact equilibrium and a least period of order log(1/epsilon)
for a given regret and distance of the payoff from a target. The proofs of these notes were not verified here. What this paper adds for the forked class is the
absence of exact equilibrium for four or more players, the lower bound on the period of every periodic profile,
and the description of the tables with zero pair rewards that have an exact equilibrium.

## How to run

The programs are written in Python 3 and use only the standard library. `code/README.md` gives the command of
each program, the statement of the paper that it supports and the last line that it prints. Run every command
from the folder `code/`:

- `python3 check_center_calendars.py` builds the two periodic profiles at the midpoint table for
  epsilon = 1e-12 and computes their regret exactly (21 dates on each route, regret 3/(4 10^12)); about one
  second.
- `python3 check_regret_independently.py` computes the same regret by another method; about twelve seconds.
- `python3 check_zero_tie_patterns.py` checks, for 3 to 6 players and all patterns of zero and positive pair
  rewards at the central table, that the three-date cycle of a route is an exact equilibrium exactly when its
  three pair rewards are zero; about two seconds.

All arithmetic is exact (Python fractions). The saved outputs are in `code/outputs/`.

## How to build the paper

Run `pdflatex forked.tex` three times in `paper/`. The reference list is written out in the source, so no
bibliography program is needed.

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of two AI systems, Claude Fable 5.2
(Anthropic) and Astra 6.2 (OpenAI), inside his own AI modeling tool, Economic Modeling Studio ("The Studio"),
https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance;
see the section of that name in the paper. The author has read the statements of the results and followed the overall structure of the proofs, but has not checked every argument line by line. The line-by-line verification was delegated to separate AI-assisted checks of the arguments, with corrections where needed. The author is responsible for the content and for any errors.

The views expressed are those of the author and do not necessarily represent the views of the IMF, its Executive
Board, or IMF management.

## Licence

Paper, saved outputs and text: CC BY 4.0. Programs: MIT License. See `LICENSE`.

## How to cite

Atashbar, T. (2026). *Exact Nonexistence and Logarithmic Periods in Forked Quitting Games.* Version 1.0, 10 December 2026. https://doi.org/10.5281/zenodo.25072200 (all versions); https://github.com/tatashbar/quitting-games-forked-nonexistence.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
