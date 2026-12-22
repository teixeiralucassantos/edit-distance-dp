import random

from edit_distance_dp import edit_distance, edit_operations


def _apply_ops(ops):
    result = []
    for op, _, to_char in ops:
        if op in ("match", "substitute", "insert"):
            result.append(to_char)
    return "".join(result)


class TestEditDistance:
    def test_a_classic_example(self):
        assert edit_distance("horse", "ros") == 3

    def test_another_classic_example(self):
        assert edit_distance("intention", "execution") == 5

    def test_two_empty_strings(self):
        assert edit_distance("", "") == 0

    def test_one_string_empty(self):
        assert edit_distance("abc", "") == 3
        assert edit_distance("", "abc") == 3

    def test_identical_strings(self):
        assert edit_distance("same", "same") == 0


class TestEditOperations:
    def test_the_operation_sequence_actually_rebuilds_the_target(self):
        ops = edit_operations("horse", "ros")
        assert _apply_ops(ops) == "ros"

    def test_the_operation_sequence_cost_matches_the_distance(self):
        source, target = "intention", "execution"
        ops = edit_operations(source, target)
        cost = sum(1 for op, _, _ in ops if op != "match")
        assert cost == edit_distance(source, target)

    def test_identical_strings_produce_only_matches(self):
        ops = edit_operations("abc", "abc")
        assert all(op == "match" for op, _, _ in ops)


class TestRandomStressWithReconstruction:
    def test_many_random_string_pairs_have_a_consistent_operation_sequence(self):
        """The core correctness property: for many random string
        pairs, the traceback-reconstructed operation sequence must
        (a) have a total operation cost exactly equal to the DP
        table's own distance, and (b) actually transform the
        source into the target when applied - confirming the
        traceback correctly follows the same recurrence the
        forward DP pass used, not just an approximation of it."""
        rng = random.Random(1)
        for _ in range(200):
            source = "".join(rng.choice("abc") for _ in range(rng.randint(0, 8)))
            target = "".join(rng.choice("abc") for _ in range(rng.randint(0, 8)))
            distance = edit_distance(source, target)
            ops = edit_operations(source, target)
            cost = sum(1 for op, _, _ in ops if op != "match")
            consumed = sum(1 for op, _, _ in ops if op in ("match", "substitute", "delete"))
            assert cost == distance
            assert consumed == len(source)
            assert _apply_ops(ops) == target
