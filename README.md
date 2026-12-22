# edit-distance-dp

Minimum edit distance between two strings, built entirely from
scratch via dynamic programming: the fewest single-character
insertions, deletions, and substitutions needed to turn one string
into the other, plus an actual operation sequence achieving it.

## Decisions worth knowing

- **A 2D table avoids the exponential blowup of trying every
  possible alignment directly**: `table[i][j]` holds the edit
  distance between the first `i` characters of the source and the
  first `j` characters of the target, built up from smaller
  subproblems that are each solved exactly once.
- **`edit_operations` reconstructs an actual solution via
  traceback**, not just the optimal cost: walking backward from
  `table[m][n]` to `table[0][0]`, at each step checking which of
  the forward recurrence's three possible sources (match/carry,
  substitute, delete, insert) actually produced the current cell's
  value, and following that path back to the start.
- **A matching character costs nothing and carries the diagonal
  value over unchanged** - this is checked first, before any of
  the three edit operations are considered, since no operation is
  ever cheaper than doing nothing when the characters already
  agree.

## Usage

```python
from edit_distance_dp import edit_distance, edit_operations

edit_distance("horse", "ros")  # 3
edit_operations("recieve", "receive")
# [('match', 'r', 'r'), ('match', 'e', 'e'), ('substitute', 'i', 'e'),
#  ('substitute', 'e', 'i'), ('match', 'v', 'v'), ('match', 'e', 'e')]
```

## Tests

`pytest` (9 tests) plus an end-to-end demo: a spell-checker-
correction scenario (showing the actual edit steps), the classic
textbook examples, degenerate cases, and 200 random string pairs
checked for both correct cost *and* a correctly reconstructed
target string.

- `test_many_random_string_pairs_have_a_consistent_operation_sequence`
  is the strongest available correctness check - confirming the
  traceback doesn't just happen to match the right cost by luck,
  but genuinely follows the same recurrence the forward DP pass
  used, verified by actually applying the reconstructed operations
  and checking the result.

## Known limitations

- All three operations (insert, delete, substitute) are weighted
  equally at cost 1; a weighted-edit-distance variant (e.g.
  transpositions, or different costs per operation) is not
  supported.
- This computes the O(mn) table in full; no space-optimized
  rolling-array variant is provided, so memory usage scales with
  both string lengths at once.
