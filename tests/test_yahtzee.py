import pytest

from yahtzee_ai import best_category, score_category


class TestUpperSection:
    def test_scores_only_the_matching_face_ignoring_other_dice(self):
        dice = [3, 3, 3, 5, 5]
        assert score_category(dice, "threes") == 9
        assert score_category(dice, "fives") == 10
        assert score_category(dice, "ones") == 0


class TestLowerSection:
    @pytest.mark.parametrize(
        "dice,category,expected",
        [
            ([3, 3, 3, 5, 5], "three_of_a_kind", 19),
            ([3, 3, 3, 5, 5], "four_of_a_kind", 0),
            ([3, 3, 3, 5, 5], "full_house", 25),
            ([4, 4, 4, 4, 2], "four_of_a_kind", 18),
            ([6, 6, 6, 6, 6], "yahtzee", 50),
            ([6, 6, 6, 6, 6], "chance", 30),
        ],
    )
    def test_each_category_scores_correctly(self, dice, category, expected):
        assert score_category(dice, category) == expected


class TestStraightsNeedTrueConsecutiveness:
    def test_a_small_straight_subset_scores_thirty(self):
        assert score_category([1, 2, 3, 4, 6], "small_straight") == 30

    def test_a_non_consecutive_set_with_a_gap_scores_zero(self):
        """{1, 2, 4, 5, 6} has 5 distinct values but no run of 4
        consecutive ones (3 is missing), unlike a naive
        "4 distinct values" check would wrongly accept."""
        assert score_category([1, 2, 4, 5, 6], "small_straight") == 0

    def test_a_large_straight_is_recognized(self):
        assert score_category([2, 3, 4, 5, 6], "large_straight") == 40


class TestBestCategory:
    def test_picks_the_actual_highest_scoring_available_category(self):
        dice = [5, 5, 5, 5, 2]
        available = ["ones", "fives", "four_of_a_kind", "yahtzee", "chance"]
        _, score = best_category(dice, available)
        manual_max = max(score_category(dice, c) for c in available)
        assert score == manual_max
