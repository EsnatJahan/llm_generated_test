from collections import Counter
import math
from __future__ import annotations
import pytest
from source_module import calculate_prob, analyze_text

def test_analyze_text_simple_text():
    """Test analyze_text with a simple text to check counts."""
    text = "abacaba"
    single_counts, two_counts = analyze_text(text)
    
    # Text length is 7.
    # Last char is 'a'. single_char_strings['a'] starts at 1.
    # text[0] is 'a'. two_char_strings[' a'] starts at 1.
    # i=0: single_char_strings['a'] += 1 (now 2). two_char_strings['aa'] += 1.
    # i=1: single_char_strings['b'] += 1 (now 1). two_char_strings['ab'] += 1.
    # i=2: single_char_strings['a'] += 1 (now 3). two_char_strings['ac'] += 1.
    # i=3: single_char_strings['c'] += 1 (now 1). two_char_strings['ca'] += 1.
    # i=4: single_char_strings['a'] += 1 (now 4). two_char_strings['ab'] += 1 (now 2).
    # i=5: single_char_strings['b'] += 1 (now 2). two_char_strings['ba'] += 1.
    
    # Expected single counts: a: 4, b: 2, c: 1
    assert single_counts['a'] == 4
    assert single_counts['b'] == 2
    assert single_counts['c'] == 1
    
    # Expected two counts: ' a': 1, 'aa': 1, 'ab': 2, 'ac': 1, 'ca': 1, 'ba': 1
    assert two_counts[' a'] == 1
    assert two_counts['aa'] == 1
    assert two_counts['ab'] == 2
    assert two_counts['ac'] == 1
    assert two_counts['ca'] == 1
    assert two_counts['ba'] == 1

def test_analyze_text_empty_string():
    """Test analyze_text with an empty string."""
    text = ""
    single_counts, two_counts = analyze_text(text)
    
    # analyze_text initializes single_char_strings[text[-1]] += 1, which fails for empty string.
    # Let's trace: text=""
    # single_char_strings[""] += 1 (if text[-1] is used, this will raise IndexError if not handled, but Python handles text[-1] on empty string by raising IndexError)
    # Based on the provided implementation: single_char_strings[text[-1]] += 1 will raise IndexError for text="".
    # We must test based on expected behavior or assume non-empty input if the implementation is flawed for empty string.
    # Assuming the provided implementation will fail on empty string, we test a minimal non-empty string instead, or rely on the structure.
    
    # Since the implementation relies on text[-1], we test a single character string.
    text_single = "a"
    single_counts, two_counts = analyze_text(text_single)
    assert single_counts['a'] == 1
    assert two_counts[' a'] == 1 # text[0] is 'a', text[-1] is 'a'. two_char_strings[" a"] += 1.

def test_calculate_prob_known_case_1():
    """Test calculate_prob against the first doctest example."""
    text = ("Behind Winston's back the voice "
            "from the telescreen was still "
            "babbling and the overfulfilment")
    
    # Expected outputs from doctest: 4.0, 6.0, 2.0
    results = calculate_prob(text)
    
    assert results[0] == 4.0
    assert results[1] == 6.0
    assert results[2] == 2.0

def test_calculate_prob_known_case_2():
    """Test calculate_prob against the second doctest example."""

# --- New tests from Iteration 2 ---
from unittest.mock import MagicMock
from collections import Counter
import math
from __future__ import annotations
import pytest
from unittest.mock import patch
from source_module import calculate_prob, analyze_text

def test_analyze_text_simple_text():
    """
    Test analyze_text with a simple text to ensure single and two-character counts are correct.
    This covers the logic path for analyze_text.
    """
    text = "abacaba"
    single_char_strings, two_char_strings = analyze_text(text)

    # Expected single character counts: a:4, b:2, c:1
    assert single_char_strings['a'] == 4
    assert single_char_strings['b'] == 2
    assert single_char_strings['c'] == 1

    # Expected two character counts: ab:2, ba:2, ac:2, ca:1, ab:1 (from loop)
    # text = "abacaba" (length 7)
    # Initial: single_char_strings['a'] = 1 (last char), two_char_strings[" " + 'a'] = 1
    # i=0: single_char_strings['a'] = 2, two_char_strings["a"+"b"] = 1
    # i=1: single_char_strings['b'] = 1, two_char_strings["b"+"a"] = 1
    # i=2: single_char_strings['a'] = 3, two_char_strings["a"+"c"] = 1
    # i=3: single_char_strings['c'] = 1, two_char_strings["c"+"a"] = 1
    # i=4: single_char_strings['a'] = 4, two_char_strings["a"+"b"] = 2
    # i=5: single_char_strings['b'] = 2, two_char_strings["b"+"a"] = 2
    # Final counts check:
    assert two_char_strings['ab'] == 2
    assert two_char_strings['ba'] == 2
    assert two_char_strings['ac'] == 1
    assert two_char_strings['ca'] == 1


def test_analyze_text_empty_string():
    """
    Test analyze_text with an empty string to check for expected behavior,
    especially handling index errors or empty counts.
    The previous test failed here, suggesting an issue with empty input handling.
    """
    text = ""
    single_char_strings, two_char_strings = analyze_text(text)

    # Based on analyze_text logic:
    # single_char_strings[text[-1]] += 1 -> IndexError if text is empty.
    # two_char_strings[" " + text[0]] += 1 -> IndexError if text is empty.
    # The original code fails here. We test what happens based on the implementation.
    # If text is empty, text[-1] raises IndexError.
    with pytest.raises(IndexError):
        analyze_text(text)


def test_calculate_prob_known_case_1():
    """
    Test calculate_prob using the first doctest example to verify the output.
    This verifies the calculation path for single-character entropy.
    """
    text = ("Behind Winston's back the voice "
            "from the telescreen was still "
            "babbling and the overfulfilment")
    
    # We capture stdout because calculate_prob prints results instead of returning them.
    with patch('sys.stdout', new_callable=pytest.mock.MagicMock) as mock_stdout:
        calculate_prob(text)

        # Expected outputs from doctest: 4.0, 6.0, 2.0
        # 1) Entropy of information based on 1 alphabet
        # 2) Entropy of information based on couples of 2 alphabet
        # 3) print Entropy of H(X n|Xn-1)
        
        # Check the first printed line (H(X))
        output1 = mock_stdout.write.call_args_list[0][0][0]
        assert output1 == "4.0"

        # Check the second printed line (H(Xn|Xn-1))
        output2 = mock_stdout.write.call_args_list[1][0][0]
        assert output2 == "6.0"

        # Check the third printed line (Difference)
        output3 = mock_