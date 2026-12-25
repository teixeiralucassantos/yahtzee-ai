"""Yahtzee scoring engine and category advisor, built from scratch."""

from .yahtzee import CATEGORIES, best_category, score_category

__version__ = "0.1.0"

__all__ = ["score_category", "best_category", "CATEGORIES"]
