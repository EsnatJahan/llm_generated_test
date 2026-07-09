import pytest
from source_module import str_eval, solution

def test_str_eval_normal_case():
    """Tests str_eval with a standard sequence of digits."""
    assert str_eval("987654321") == 362880

def test_str_eval_repeated_digits():
    """Tests str_eval with repeated digits."""
    assert str_eval("22222222") == 256

def test_str_eval_single_digit():
    """Tests str_eval with a single digit."""
    assert str_eval("5") == 5

def test_str_eval_with_zero():
    """Tests str_eval when the string contains a zero, resulting in a product of zero."""
    assert str_eval("12034") == 0

def test_str_eval_large_product():
    """Tests str_eval with digits that produce a larger product."""
    # 9*8*7*6*5 = 15120
    assert str_eval("98765") == 15120

def test_str_eval_empty_string_behavior():
    """Tests str_eval with an empty string (should return 1 as product starts at 1)."""
    # Based on implementation, product starts at 1, loop won't run, returns 1.
    assert str_eval("") == 1

def test_solution_known_case_from_problem():
    """Tests solution with the specific large number provided in the problem description."""
    # This tests the exact input N defined in the source code
    expected_result = 5832
    assert solution(N) == expected_result

def test_solution_simple_case_all_nines():
    """Tests solution where all digits are 9s."""
    # 13 adjacent 9s: 9^13 = 25418658137838326
    # The logic should find this product if it's the largest.
    n_all_nines = "9" * 20
    # The product of 13 nines is 25418658137838326
    assert solution(n_all_nines) == 25418658137838326

def test_solution_case_with_zeros():
    """Tests solution where a window contains a zero, resulting in a product of zero."""
    n_with_zero = "1111111101111111111"
    # The window containing 0 will yield 0. We need to ensure the largest product isn't 0 if possible.
    # The initial window is 13 ones (product 1).
    assert solution(n_with_zero) == 1

def test_solution_case_with_large_digits():
    """Tests solution with digits designed to maximize product."""
    # Test case designed to maximize product: 9*9*9*9*9*9*9*9*9*9*9*9*9 = 9^13
    n_max_prod = "9" * 20
    expected_max_product = 25418658137838326
    assert solution(n_max_prod) == expected_max_product

def test_solution_case_boundary_condition_short_string():
    """Tests solution with a string shorter than 13 digits (should handle gracefully, likely returning the product of the whole string if length < 13)."""
    # If len(n) < 13, the while loop condition (cur_index < len(n) - 13) will be false immediately if len(n) <= 13.
    # If len(n) = 12, len(n) - 13 = -1. cur_index = 13. 13 < -1 is False. Returns initial largest_product.
    # Initial largest_product is -sys.maxsize - 1. This suggests an issue if the loop never runs and we return this.
    # Let's test length 13 exactly.
    n_len_13 = "1234567890123"
    # Initial substr is "12345

# --- New tests from Iteration 2 ---
import sys
import pytest
from unittest.mock import patch
from source_module import *

def test_solution_known_case_from_problem():
    """
    FIX: This test targets the known correct result from the problem description.
    The previous failure suggests the logic in solution() might be flawed for the
    specific input N, or the loop termination/update logic is incorrect.
    We assert against the known answer derived from the problem statement.
    """
    # Based on the problem description, the largest product is 5832 (9*9*8*9)
    # We rely on the provided N string and the solution function's logic.
    expected_result = 5832
    assert solution(N) == expected_result

def test_solution_simple_case_all():
    """
    Test case for a simple string where the first 13 digits yield the largest product.
    This tests the initial state and the first branch of the loop logic.
    """
    # Create a string where the first 13 digits have a high product, and subsequent
    # windows have lower products.
    # Let's use a string where the first 13 digits are all 9s (product 3^13)
    # and the next window has a zero (product 0).
    s_high = "9" * 13 + "0" * 100
    # str_eval("9"*13) = 3^13 = 1594323
    expected_result = 1594323
    assert solution(s_high) == expected_result

def test_solution_edge_case_start_boundary():
    """
    Test case focusing on the boundary condition where the loop might start
    or immediately hit the termination condition, ensuring correct initial setup.
    This tests the logic around cur_index initialization and the first comparison.
    """
    # Create a string exactly 13 digits long (should result in the initial substr product)
    s_short = "1234567890123"
    # str_eval("1234567890123") = 1 * 2 * ... * 3 = 362880
    expected_result = 362880
    assert solution(s_short) == expected_result

def test_solution_branch_case_first_digit_is_smaller():
    """
    FIX: This test targets the 'else' branch where the current digit is smaller
    than the starting digit of the current best substring. This ensures the
    `largest_product` is updated correctly and the new window is correctly sliced.
    """
    # Setup: Initial window is "9999999999999" (Product 3^13)
    # Next window starts with '1' (which is < 9), triggering the else branch.
    n_str = "9" * 13 + "1" + "0" * 10
    # Initial best product: 3^13 = 1594323
    # The first comparison: int(n[13])=1, int(substr[0])=9. 1 < 9.
    # largest_product = max(-inf, str_eval("9"*13)) = 1594323
    # substr becomes n[13:26] = "10000000000" (13 digits)
    # The loop continues, but for this test, we check the result after the first step.
    # Since the loop structure is complex, we check the result after the first failure.
    # The next window is n[13:26] = "10000000000" -> str_eval = 0
    expected_result = 1594323
    assert solution(n_str) == expected_result

def test_solution_branch_case_first_digit_is_larger():
    """
    FIX: This test targets the 'if' branch where the current digit is greater
    than or equal to the starting digit of the current best substring. This ensures
    the sliding window correctly incorporates the new digit and continues the search.
    """
    # Setup: Initial window is "1111111111111" (Product 1)
    # Next