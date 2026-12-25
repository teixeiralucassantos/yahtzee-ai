"""A Yahtzee scoring engine and category advisor - built from
scratch - computes the exact score a given dice roll would earn in
any of the 13 standard categories, and recommends whichever
available category earns the most points right now.

## Why each category's scoring rule is genuinely different

The upper-section categories (ones through sixes) score the sum of
just the matching die faces, ignoring every other die entirely.
The lower-section categories each check for a structural pattern in
the dice counts - three or four dice sharing a face, a 3-and-2
split of two different faces (full house), four or five consecutive
values (straights) - and pay a fixed amount if the pattern holds,
regardless of which specific faces made it happen (except Yahtzee
and chance, which care about the actual face values). Computing a
roll's score for every category means implementing each of these
genuinely distinct rules rather than one general formula.

## Why straights need a check for consecutive runs, not just face presence

A small straight requires four *consecutive* values present among
the dice (1-2-3-4, 2-3-4-5, or 3-4-5-6) - checking only "are there 4
distinct values" would wrongly accept a non-consecutive set like
{1, 2, 4, 6}. The check works by testing each of the three possible
four-value consecutive windows directly against the set of distinct
values rolled, rather than trying to detect "consecutiveness" more
cleverly; the large straight is the same idea with a single
required 5-value window (1-2-3-4-5 or 2-3-4-5-6).

## Why `best_category` only considers categories still available

A player can only score each of the 13 categories once per game -
recommending the highest-scoring category for the current roll
would be useless (and would silently corrupt a real scorecard) if
it suggested a category already filled in, so the set of still-open
categories is required input, not an afterthought.
"""

from __future__ import annotations

from collections import Counter

__all__ = ["score_category", "best_category", "CATEGORIES"]

CATEGORIES = [
    "ones", "twos", "threes", "fours", "fives", "sixes",
    "three_of_a_kind", "four_of_a_kind", "full_house",
    "small_straight", "large_straight", "yahtzee", "chance",
]

_UPPER_FACE = {"ones": 1, "twos": 2, "threes": 3, "fours": 4, "fives": 5, "sixes": 6}

_SMALL_STRAIGHT_WINDOWS = [{1, 2, 3, 4}, {2, 3, 4, 5}, {3, 4, 5, 6}]
_LARGE_STRAIGHTS = [{1, 2, 3, 4, 5}, {2, 3, 4, 5, 6}]


def score_category(dice, category):
    """Returns the score `dice` (a list of 5 ints, 1-6) would earn
    in `category`."""
    counts = Counter(dice)
    distinct = set(dice)
    total = sum(dice)

    if category in _UPPER_FACE:
        face = _UPPER_FACE[category]
        return face * counts[face]

    if category == "three_of_a_kind":
        return total if any(count >= 3 for count in counts.values()) else 0

    if category == "four_of_a_kind":
        return total if any(count >= 4 for count in counts.values()) else 0

    if category == "full_house":
        sorted_counts = sorted(counts.values())
        return 25 if sorted_counts == [2, 3] else 0

    if category == "small_straight":
        return 30 if any(window <= distinct for window in _SMALL_STRAIGHT_WINDOWS) else 0

    if category == "large_straight":
        return 40 if distinct in _LARGE_STRAIGHTS else 0

    if category == "yahtzee":
        return 50 if len(distinct) == 1 else 0

    if category == "chance":
        return total

    raise ValueError(f"unknown category: {category!r}")


def best_category(dice, available_categories):
    """Returns `(category, score)` for whichever category in
    `available_categories` scores the most for `dice`."""
    scored = [(score_category(dice, category), category) for category in available_categories]
    best_score, best_cat = max(scored)
    return best_cat, best_score
