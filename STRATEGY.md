# Strategy — knapsack-blitz-r6

Exact 0/1 knapsack, scored by CPU time net of a null entry, measured in fresh
processes per test file. Every case meets one of the bounty's four bounds
(n·W ≤ 2·10⁶, n·Σv ≤ 2·10⁶, n ≤ 30, or everything fits), so the solver picks
the cheapest exact method per case. Round 6 is built from fresh-process,
per-shape benchmarks against round 5 (server rank 41 at 21,300 µs): every
dispatch threshold below comes from subprocess-per-file medians net of a
null process, never from in-process timings. The headline findings that
shaped this round: branch and bound beats both SWAR DPs by 4–50× on random
shapes (practice, sparse-usable, value shapes), the SWAR capacity DP wins
where densities are near-equal (the N=150, v≈w+800 shape), and per-process
compile time is a first-order cost on the small dev files, so the entry is
kept compact.

## Pipeline

1. **Parse once.** The whole input file is read as bytes and split with
   `map(int, data.split())`; cases are sliced out of the flat integer list
   with strided slices. C-speed `sum` checks the all-fit case first; a
   cheap packed-DP gate (`(W+1)·(bit_length(Σv)+1) ≤ 200000` and
   `N·bits ≤ 600000`) routes small cases straight into the SWAR capacity
   DP over the strided slices with no item-list construction; `max(ws) ≤ W`
   sends the rest to the solver as a plain zip; only cases with unusable
   items pay for a filtered item list.
2. **Weight-grouping prune (W ≤ 5000, n > 4W).** Items are bucketed by
   weight (append methods prebound) and only the top `W // w` values per
   weight survive: no feasible solution uses more than `W // w` items of
   weight `w`, and it would pick the most valuable ones. This collapses
   the N=20,000 / W=60 case to a few hundred items before any solver runs.
3. **Branch and bound with LP core fixing (first choice).** Items are
   sorted by density (float key, then an exact cross-multiplication
   insertion fix so the fractional bound is always valid; a Fraction sort
   is the fallback if float order is pathological). Two greedy incumbents
   (density fill, and force-the-break-item fill) set the bar; reduced
   costs against the break item fix every item whose LP slack exceeds the
   optimality gap, leaving a core of typically 3–24 items on random
   shapes. The core is solved by DFS with the fractional bound, the break
   index carried in the stack state so no bisect runs per node. If the
   core stays above 35 items while a DP row is cheap (≤ 400,000 packed
   bits), the case goes to that DP instead — the near-equal-density shape
   where the LP bound is weak. Node budgets (1,200 core / 6,000 full;
   800 / 2,500 for n ≤ 34) fall back to the cheaper DP, so worst-case
   behaviour is bounded by the DP the case's bound guarantees.
4. **SWAR DP over capacities.** The capacity DP row is packed into one
   Python integer with B-bit fields (B = bit_length(Σv)+1: every field
   stays below 2^(B−1), so the guard-bit parallel max never borrows or
   carries between fields). Each item is a shift, a parallel add, a mask,
   and a guard-bit parallel max — about a dozen big-integer ops whose
   cost scales with W·B bits in C. The per-(W,B) constants and per-weight
   shift/mask pairs are cached across cases, so a batch of 1,500 small
   cases pays constant construction once per distinct (W,B). The same
   routine serves the small-case fast path over strided slices, filtering
   unusable items inline.
5. **Grouped SWAR DP over values.** The mirror image: fields hold the
   minimum weight achieving each value, capped at W+1 so the field width
   only needs bit_length(2W+1)+1. Items are grouped by value; each group
   contributes prefix sums of its smallest weights, one shift-add-min per
   prefix length, stopping when the prefix weight passes W. The answer is
   extracted with one parallel compare plus `bit_length`. Used when Σv is
   the small dimension and branch and bound does not close the case.
6. **Pareto frontier, then packed meet-in-the-middle (n ≤ 34).** When
   both DP rows are large, branch and bound runs first with a tight
   budget; if it does not close, a Pareto frontier (Timsort merges the
   two sorted runs) with a 2,500-entry cap, then meet-in-the-middle:
   subsets are packed into single integers `(w << VB) | v` so generation
   is a C-speed `map` add and sorting is an integer sort; the second
   half becomes a weight-sorted cumulative-max array and the first half
   is answered by bisect. This is the path for the correlated
   meet-in-the-middle shape where the frontier explodes past 100,000
   entries and the LP bound is weak.

## Verification

- Official `grade-local` on the fresh kit: 100 points, 4/4 levels,
  L1 regrade byte-identical.
- Fresh-process bench (subprocess per file, median of 41 interleaved
  rounds, net of a null process) against round 5 on the 4 dev examples
  plus replicas of all 10 hidden shapes: round 6 wins total, dev, and
  hidden subtotals in two consecutive runs.
- Fuzz: 383 in-spec cases (edge cases, proportional values, capacity /
  value / meet-in-the-middle / correlated / duplicate / sparse shapes)
  against an independent reference (meet-in-the-middle brute force for
  n ≤ 34, textbook DPs otherwise): 0 mismatches.
