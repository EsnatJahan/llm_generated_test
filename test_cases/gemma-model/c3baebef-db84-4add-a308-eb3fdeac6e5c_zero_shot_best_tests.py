from __future__ import annotations
import pytest
from source_module import *

def test_encrypt_part_normal_case():
    """Tests __encrypt_part with a standard input string."""
    # Based on doctest: __encrypt_part('ASK', TEST_CHARACTER_TO_NUMBER) == '132111112'
    expected = '132111112'
    result = __encrypt_part('ASK', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

def test_encrypt_part_empty_string():
    """Tests __encrypt_part with an empty message part."""
    expected = ""
    result = __encrypt_part('', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

def test_decrypt_part_normal_case():
    """Tests __decrypt_part with a standard input string."""
    # Based on doctest: __decrypt_part('ABCDE', TEST_CHARACTER_TO_NUMBER) == ('11111', '21131', '21122')
    expected = ('11111', '21131', '21122')
    result = __decrypt_part('ABCDE', TEST_CHARACTER_TO_NUMBER)
    assert result == expected

def test_decrypt_part_edge_case_length_mismatch():
    """Tests __decrypt_part behavior when message length is not divisible by 3 (implicitly handled by logic)."""
    # The implementation relies on len(message_part) to split the joined string.
    # Test with a length that results in uneven splits if the logic were flawed, but here we test the documented behavior.
    # Since the logic splits based on len(message_part), we test a case where the length is a multiple of 3.
    # Test with a message length of 3.
    # 'ABC' -> '1112113' -> ('111', '211', '3') -- Wait, the implementation logic is:
    # for digit in this_part: tmp += digit; if len(tmp) == len(message_part): result.append(tmp); tmp = ""
    # For 'ABC' (length 3):
    # 1. tmp='1', tmp='11', tmp='111'. len(tmp)==3. result=['111'], tmp=""
    # 2. tmp='2', tmp='21', tmp='211'. len(tmp)==3. result=['111', '211'], tmp=""
    # 3. tmp='3', tmp='31', tmp='311'. len(tmp)==3. result=['111', '211', '311'], tmp=""
    # This seems wrong based on the docstring example ('ABCDE' length 5 -> 3 parts).
    # Let's re-examine __decrypt_part logic vs docstring:
    # Docstring: __decrypt_part('ABCDE', ...) -> ('11111', '21131', '21122')
    # 'ABCDE' -> '11111' + '21131' + '21122' (Total length 15)
    # The implementation logic:
    # message_part='ABCDE' (len 5). this_part='11111211321122' (len 15)
    # Loop runs 15 times.
    # i=0..4: tmp builds up to length 5. result.append(tmp). tmp resets. (3 times)
    # i=5..9: tmp builds up to length 5. result.append(tmp). tmp resets. (3 times)
    # i=10..14: tmp builds up to length 5. result.append(tmp). tmp resets. (3 times)
    # This confirms the implementation correctly splits the concatenated string into chunks of size len(message_part).
    
    # Test with a message length that is a multiple of 3 (e.g., length 3)
    # 'ABC' -> '1112113' (len 9). len(message_part)=3. Should yield 3 parts of length 3.
    # '1112113' ->