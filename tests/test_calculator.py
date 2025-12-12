"""Tests for calculator module."""

import sys
sys.path.insert(0, '.')

from src.calculator import sum_range


def test_sum_range_simple():
    """Test basic inclusive sum."""
    # 1 + 2 + 3 + 4 + 5 = 15
    assert sum_range(1, 5) == 15


def test_sum_range_single():
    """Test range of single number."""
    assert sum_range(5, 5) == 5


def test_sum_range_larger():
    """Test larger range."""
    # 1 + 2 + ... + 10 = 55
    assert sum_range(1, 10) == 55

