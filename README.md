# yahtzee-ai

A Yahtzee scoring engine and category advisor - built entirely
from scratch - computes the exact score a given dice roll would
earn in any of the 13 standard categories, and recommends whichever
still-available category earns the most points right now.

## Decisions worth knowing

- **Each category's rule is genuinely different, not one formula**:
  upper-section categories sum just the matching face; lower-section
  categories check structural patterns in the dice counts (three or
  four of a kind, a 3-and-2 split for full house, consecutive runs
  for straights) and pay a fixed amount when the pattern holds.
- **Straights check real consecutive windows, not just distinct-value
  count**: a small straight tests each of the three possible
  4-value consecutive windows (`{1,2,3,4}`, `{2,3,4,5}`, `{3,4,5,6}`)
  directly against the distinct values rolled - checking only "are
  there 4 distinct values" would wrongly accept a non-consecutive
  set like `{1, 2, 4, 6}`.
- **`best_category` requires the set of still-open categories**: a
  real scorecard fills each category exactly once, so recommending
  a category already used would be worse than useless - the caller
  must supply what's actually still available.

## Usage

```python
from yahtzee_ai import score_category, best_category

score_category([3, 3, 3, 5, 5], "full_house")       # 25
best_category([4, 4, 4, 4, 4], ["yahtzee", "chance"]) # ("yahtzee", 50)
```

## Tests

`pytest` (11 tests, including a parametrized sweep of lower-section
categories and the straight-window edge case) plus an end-to-end
demo: a 5-roll simulated scorecard filling a different category
each time, and a five-of-a-kind roll correctly preferring the
Yahtzee category over its alternatives.

- `test_a_non_consecutive_set_with_a_gap_scores_zero` is the
  strongest available correctness check for the straight logic -
  the exact subtlety a naive "count distinct values" implementation
  would get wrong.

## Known limitations

- Does not implement the Yahtzee bonus rule (an extra 100 points for
  rolling a second, third, etc. Yahtzee after the category is
  already filled) or the upper-section 35-point bonus for reaching
  63+ - both are standard extensions this scoring engine doesn't
  cover.
- `best_category` is a single-roll greedy recommendation - it does
  not look ahead at how filling one category now affects the value
  of future rolls, which real optimal Yahtzee strategy would
  consider.
