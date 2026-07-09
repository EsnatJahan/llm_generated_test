from collections.abc import Generator
import pytest
from source_module import fibonacci_generator, solution

def test_fibonacci_generator_first_terms():
    """Tests the first few values yielded by fibonacci_generator."""
    gen = fibonacci_generator()
    assert next(gen) == 1
    assert next(gen) == 2
    assert next(gen) == 3
    assert next(gen) == 5
    assert next(gen) == 8

def test_fibonacci_generator_sequence_progression():
    """Tests the progression of the Fibonacci sequence generation."""
    gen = fibonacci_generator()
    # Sequence starts: 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, ...
    assert next(gen) == 1
    assert next(gen) == 2
    assert next(gen) == 3
    assert next(gen) == 5
    assert next(gen) == 8

def test_solution_known_values():
    """Tests solution function against known correct values from documentation."""
    assert solution(1000) == 4782
    assert solution(100) == 476
    assert solution(50) == 237
    assert solution(3) == 12

def test_solution_boundary_case_small_n():
    """Tests solution for a small number of digits (n=3)."""
    # F1=1 (1 digit), F2=1 (1 digit), F3=2 (1 digit), F4=3 (1 digit), F5=5 (1 digit), F6=8 (1 digit), F7=13 (2 digits), F8=21 (2 digits), F9=34 (2 digits), F10=55 (2 digits), F11=89 (2 digits), F12=144 (3 digits)
    # The first term with 3 digits is F12. The function returns index + 1 (12 + 1 = 13? Wait, docstring says 12)
    # Let's re-read the logic: while len(str(next(gen))) < n: answer += 1; return answer + 1
    # If n=3:
    # 1. next()=1, len=1 < 3. answer=2.
    # 2. next()=2, len=1 < 3. answer=3.
    # 3. next()=3, len=1 < 3. answer=4.
    # 4. next()=5, len=1 < 3. answer=5.
    # 5. next()=8, len=1 < 3. answer=6.
    # 6. next()=13, len=2 < 3. answer=7.
    # 7. next()=21, len=2 < 3. answer=8.
    # 8. next()=34, len=2 < 3. answer=9.
    # 9. next()=55, len=2 < 3. answer=10.
    # 10. next()=89, len=2 < 3. answer=11.
    # 11. next()=144, len=3 is NOT < 3. Loop terminates.
    # Returns answer + 1 = 11 + 1 = 12. This matches the docstring.
    assert solution(3) == 12

def test_solution_boundary_case_n_equals_1():
    """Tests solution when n=1 (first term with 1 digit)."""
    # F1=1. len(str(1)) = 1. 1 < 1 is False. Loop doesn't run. answer=1. Returns 1 + 1 = 2?
    # Let's trace solution(1):
    # answer = 1
    # gen = fibonacci_generator()
    # next(gen) = 1. len(str(1)) = 1. 1 < 1 is False.
    # return answer + 1 = 1 + 1 = 2.
    # If the requirement is the index of the first term to contain N digits, F1=1 has 1 digit. Index should be 1.
    # The implementation seems to be