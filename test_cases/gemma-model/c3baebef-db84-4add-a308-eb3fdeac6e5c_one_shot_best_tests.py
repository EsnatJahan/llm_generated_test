from __future__ import annotations
import pytest
from source_module import __encrypt_part, __decrypt_part, __prepare, encrypt_message, decrypt_message

# Fixture to provide the standard test character mapping for use in tests
@pytest.fixture
def test_char_to_number():
    """Provides the TEST_CHARACTER_TO_NUMBER dictionary."""
    return TEST_CHARACTER_TO_NUMBER

# --- Tests for __encrypt_part ---

def test_encrypt_part_known_case():
    """Tests __encrypt_part with the example case from the docstring."""
    expected = '132111112'
    result = __encrypt_part('ASK', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

def test_encrypt_part_empty_message():
    """Tests __encrypt_part with an empty message part."""
    expected = ""
    result = __encrypt_part('', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

def test_encrypt_part_single_character():
    """Tests __encrypt_part with a single character."""
    # 'A' maps to '111'
    expected = '1' + '1' + '1'
    result = __encrypt_part('A', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

def test_encrypt_part_multiple_characters():
    """Tests __encrypt_part with multiple characters."""
    # 'AB' -> '111' + '112'
    expected = '111112'
    result = __encrypt_part('AB', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

# --- Tests for __decrypt_part ---

def test_decrypt_part_known_case():
    """Tests __decrypt_part with the example case from the docstring."""
    expected = ('11111', '21131', '21122')
    result = __decrypt_part('ABCDE', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

def test_decrypt_part_length_three():
    """Tests __decrypt_part when the message length is exactly 3."""
    # 'ABC' -> '111' + '113' + '111'
    expected = ('111', '113', '111')
    result = __decrypt_part('ABC', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

def test_decrypt_part_length_six():
    """Tests __decrypt_part when the message length is 6."""
    # 'ABCDEF' -> '11111' + '21131' + '21122'
    expected = ('11111', '21131', '21122')
    result = __decrypt_part('ABCDEF', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

def test_decrypt_part_edge_case_short_message():
    """Tests __decrypt_part with a message shorter than 3 characters (should handle based on logic)."""
    # If message length is 2, it should return 2 groups of length 1 and one empty group,
    # but the implementation relies on len(message_part) for splitting.
    # For 'AB', this will likely result in an index error if result[2] is accessed,
    # but the implementation explicitly returns result[0], result[1], result[2].
    # Let's test based on the logic: len('AB')=2.
    # tmp='A', len(tmp)!=2. tmp='AB', len(tmp)==2. result=['AB'], tmp=''.
    # This will cause IndexError on result[2]. We test what the code *should* do if it works.
    # Given the implementation: result will have length 1 if len(message_part) is not a multiple of len(message_part) (which is impossible).
    # If len(message_part)=2, result will be ['AB']. Accessing result[2] will fail.
    with pytest.raises(IndexError):
        __decrypt_part('AB', TEST_CHARACTER_TO_NUMBER)

# --- Tests for __prepare ---

def test_prepare_successful_case():
    """Tests __prepare with a valid message and alphabet."""
    message = 'I aM a BOy'
    alphabet = 'abCdeFghijkLmnopqrStuVwxYZ+'