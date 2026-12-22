"""Minimum edit distance between two strings, built from scratch
via dynamic programming: the fewest single-character insertions,
deletions, and substitutions needed to turn one string into the
other, computed bottom-up in a 2D table rather than the
exponential number of ways a naive recursive exploration of every
alignment would need to check."""

from __future__ import annotations

__all__ = ["edit_distance", "edit_operations"]


def edit_distance(source: str, target: str) -> int:
    """Returns the minimum number of single-character insertions,
    deletions, and substitutions needed to turn `source` into
    `target`.

    `table[i][j]` holds the edit distance between the first `i`
    characters of `source` and the first `j` characters of
    `target`. The base cases - turning an empty prefix into a
    prefix of length `k` (or vice versa) - cost exactly `k`
    insertions (or deletions). Each other cell is filled from
    cells already computed: if the two characters at this position
    already match, no new operation is needed and the cost carries
    over diagonally unchanged; otherwise the cheapest of the three
    possible operations (insert, delete, substitute) is taken, each
    corresponding to moving from a specific neighboring cell plus
    one operation.
    """
    m, n = len(source), len(target)
    table = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        table[i][0] = i
    for j in range(n + 1):
        table[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if source[i - 1] == target[j - 1]:
                table[i][j] = table[i - 1][j - 1]
            else:
                table[i][j] = 1 + min(
                    table[i - 1][j],      # delete source[i-1]
                    table[i][j - 1],      # insert target[j-1]
                    table[i - 1][j - 1],  # substitute
                )

    return table[m][n]


def edit_operations(source: str, target: str) -> list[tuple[str, str, str]]:
    """Returns one concrete minimum-cost sequence of operations
    turning `source` into `target`, each as a
    `(operation, from_char, to_char)` triple where `operation` is
    one of `"match"`, `"insert"`, `"delete"`, or `"substitute"`
    (`from_char`/`to_char` is `""` for an insertion's missing
    source character or a deletion's missing target character).

    Builds the same DP table as `edit_distance`, then walks it
    backward from `table[m][n]` to `table[0][0]`, at each step
    picking whichever neighboring cell the forward recurrence
    would have used to produce the current cell's value - the
    standard "traceback" technique for recovering an actual
    solution from a DP table, not just its optimal cost.
    """
    m, n = len(source), len(target)
    table = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        table[i][0] = i
    for j in range(n + 1):
        table[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if source[i - 1] == target[j - 1]:
                table[i][j] = table[i - 1][j - 1]
            else:
                table[i][j] = 1 + min(
                    table[i - 1][j], table[i][j - 1], table[i - 1][j - 1]
                )

    operations: list[tuple[str, str, str]] = []
    i, j = m, n
    while i > 0 or j > 0:
        if i > 0 and j > 0 and source[i - 1] == target[j - 1]:
            operations.append(("match", source[i - 1], target[j - 1]))
            i, j = i - 1, j - 1
        elif i > 0 and j > 0 and table[i][j] == table[i - 1][j - 1] + 1:
            operations.append(("substitute", source[i - 1], target[j - 1]))
            i, j = i - 1, j - 1
        elif i > 0 and table[i][j] == table[i - 1][j] + 1:
            operations.append(("delete", source[i - 1], ""))
            i -= 1
        else:
            operations.append(("insert", "", target[j - 1]))
            j -= 1

    operations.reverse()
    return operations
