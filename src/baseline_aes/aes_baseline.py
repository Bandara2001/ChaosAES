# src/baseline_aes/aes_baseline.py

import sys
import os

# Make sure Python can find the src package from anywhere
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.baseline_aes.aes_tables import SBOX, INV_SBOX, RCON
from src.baseline_aes.aes_utils  import bytes_to_state, state_to_bytes, gmul


class AESBaseline:
    """
    AES-128 implementation using the standard static S-Box.

    This is the experimental baseline for the ChaosAES project.
    Part 3 inherits from this class and only overrides _sub_bytes
    to plug in the chaos-generated S-Box.

    Usage:
        cipher = AESBaseline(key)
        ct = cipher.encrypt(plaintext)
        pt = cipher.decrypt(ct)
    """

    def __init__(self, key: bytes):
        if len(key) != 16:
            raise ValueError("AES-128 requires exactly a 16-byte key")
        self.key = key
        self.round_keys = self._key_expansion(key)

    # ─────────────────────────────────────────────────────────────────────────
    # Public API
    # ─────────────────────────────────────────────────────────────────────────

    def encrypt(self, plaintext: bytes) -> bytes:
        """
        Encrypt a single 16-byte block of plaintext.
        Returns 16 bytes of ciphertext.
        """
        if len(plaintext) != 16:
            raise ValueError("Plaintext block must be exactly 16 bytes")

        state = bytes_to_state(plaintext)

        # Initial round key addition before any rounds
        state = self._add_round_key(state, self.round_keys[0])

        # Rounds 1 through 9: SubBytes → ShiftRows → MixColumns → AddRoundKey
        for rnd in range(1, 10):
            state = self._sub_bytes(state)
            state = self._shift_rows(state)
            state = self._mix_columns(state)
            state = self._add_round_key(state, self.round_keys[rnd])

        # Final round 10: no MixColumns
        state = self._sub_bytes(state)
        state = self._shift_rows(state)
        state = self._add_round_key(state, self.round_keys[10])

        return state_to_bytes(state)

    def decrypt(self, ciphertext: bytes) -> bytes:
        """
        Decrypt a single 16-byte block of ciphertext.
        Returns 16 bytes of plaintext.
        """
        if len(ciphertext) != 16:
            raise ValueError("Ciphertext block must be exactly 16 bytes")

        state = bytes_to_state(ciphertext)

        # Undo final round (no InvMixColumns for the last round)
        state = self._add_round_key(state, self.round_keys[10])
        state = self._inv_shift_rows(state)
        state = self._inv_sub_bytes(state)

        # Rounds 9 down to 1: AddRoundKey → InvMixColumns → InvShiftRows → InvSubBytes
        for rnd in range(9, 0, -1):
            state = self._add_round_key(state, self.round_keys[rnd])
            state = self._inv_mix_columns(state)
            state = self._inv_shift_rows(state)
            state = self._inv_sub_bytes(state)

        # Undo initial round key addition
        state = self._add_round_key(state, self.round_keys[0])

        return state_to_bytes(state)

    # ─────────────────────────────────────────────────────────────────────────
    # AES Round Operations
    # ─────────────────────────────────────────────────────────────────────────

    def _sub_bytes(self, state, sbox=None):
        """
        SubBytes: replace every byte in state using the S-Box lookup.
        Part 3 overrides this method to use the chaos S-Box instead.
        """
        s = sbox if sbox is not None else SBOX
        return [[s[state[r][c]] for c in range(4)] for r in range(4)]

    def _inv_sub_bytes(self, state):
        """Inverse SubBytes: uses INV_SBOX. Called during decryption."""
        return [[INV_SBOX[state[r][c]] for c in range(4)] for r in range(4)]

    def _shift_rows(self, state):
        """
        ShiftRows: cyclically shift each row left.
        Row 0: no shift
        Row 1: shift left by 1
        Row 2: shift left by 2
        Row 3: shift left by 3
        """
        return [
            [state[0][0], state[0][1], state[0][2], state[0][3]],
            [state[1][1], state[1][2], state[1][3], state[1][0]],
            [state[2][2], state[2][3], state[2][0], state[2][1]],
            [state[3][3], state[3][0], state[3][1], state[3][2]],
        ]

    def _inv_shift_rows(self, state):
        """
        Inverse ShiftRows: cyclically shift each row right.
        Undoes _shift_rows exactly.
        """
        return [
            [state[0][0], state[0][1], state[0][2], state[0][3]],
            [state[1][3], state[1][0], state[1][1], state[1][2]],
            [state[2][2], state[2][3], state[2][0], state[2][1]],
            [state[3][1], state[3][2], state[3][3], state[3][0]],
        ]

    def _mix_columns(self, state):
        """
        MixColumns: multiply each column by a fixed matrix in GF(2^8).
        This provides diffusion — each output byte depends on all 4 input bytes.
        """
        result = [[0] * 4 for _ in range(4)]
        for c in range(4):
            result[0][c] = (gmul(2, state[0][c]) ^ gmul(3, state[1][c]) ^
                            state[2][c]           ^ state[3][c])
            result[1][c] = (state[0][c]           ^ gmul(2, state[1][c]) ^
                            gmul(3, state[2][c])  ^ state[3][c])
            result[2][c] = (state[0][c]           ^ state[1][c] ^
                            gmul(2, state[2][c])  ^ gmul(3, state[3][c]))
            result[3][c] = (gmul(3, state[0][c])  ^ state[1][c] ^
                            state[2][c]           ^ gmul(2, state[3][c]))
        return result

    def _inv_mix_columns(self, state):
        """
        Inverse MixColumns: multiply by the inverse matrix in GF(2^8).
        Undoes _mix_columns exactly.
        """
        result = [[0] * 4 for _ in range(4)]
        for c in range(4):
            result[0][c] = (gmul(0x0e, state[0][c]) ^ gmul(0x0b, state[1][c]) ^
                            gmul(0x0d, state[2][c]) ^ gmul(0x09, state[3][c]))
            result[1][c] = (gmul(0x09, state[0][c]) ^ gmul(0x0e, state[1][c]) ^
                            gmul(0x0b, state[2][c]) ^ gmul(0x0d, state[3][c]))
            result[2][c] = (gmul(0x0d, state[0][c]) ^ gmul(0x09, state[1][c]) ^
                            gmul(0x0e, state[2][c]) ^ gmul(0x0b, state[3][c]))
            result[3][c] = (gmul(0x0b, state[0][c]) ^ gmul(0x0d, state[1][c]) ^
                            gmul(0x09, state[2][c]) ^ gmul(0x0e, state[3][c]))
        return result

    def _add_round_key(self, state, round_key: bytes):
        """
        AddRoundKey: XOR the state with the round key.
        The round key is converted to a state matrix first.
        """
        rk = bytes_to_state(round_key)
        return [[state[r][c] ^ rk[r][c] for c in range(4)] for r in range(4)]

    # ─────────────────────────────────────────────────────────────────────────
    # Key Expansion
    # ─────────────────────────────────────────────────────────────────────────

    def _key_expansion(self, key: bytes) -> list:
        """
        AES-128 Key Schedule.
        Expands the 16-byte key into 11 round keys (one per round + initial).
        Returns a list of 11 bytes objects, each 16 bytes long.
        """
        # Start with the original key split into 4 words of 4 bytes each
        words = [list(key[i * 4:(i + 1) * 4]) for i in range(4)]

        for i in range(4, 44):
            temp = words[i - 1][:]      # copy last word

            if i % 4 == 0:
                # RotWord: rotate left by 1 byte [a,b,c,d] → [b,c,d,a]
                # SubWord: apply SBOX to each byte
                # XOR with round constant
                temp = [
                    SBOX[temp[1]] ^ RCON[i // 4],
                    SBOX[temp[2]],
                    SBOX[temp[3]],
                    SBOX[temp[0]],
                ]

            # XOR with word 4 positions back
            words.append([words[i - 4][j] ^ temp[j] for j in range(4)])

        # Group words into 11 round keys of 16 bytes each
        round_keys = []
        for i in range(11):
            rk_bytes = []
            for w in words[i * 4:(i + 1) * 4]:
                rk_bytes.extend(w)
            round_keys.append(bytes(rk_bytes))

        return round_keys


# ─────────────────────────────────────────────────────────────────────────────
# Self-test — run this file directly to verify your implementation
# Command: python src/baseline_aes/aes_baseline.py
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":

    print("=" * 55)
    print("AES-128 Baseline Self-Test")
    print("=" * 55)

    # ── Test 1: NIST FIPS 197 official test vector ────────────────────────────
    # Source: NIST FIPS 197, Appendix B
    KEY       = bytes.fromhex("2b7e151628aed2a6abf7158809cf4f3c")
    PLAINTEXT = bytes.fromhex("3243f6a8885a308d313198a2e0370734")
    EXPECTED  = bytes.fromhex("3925841d02dc09fbdc118597196a0b32")

    cipher = AESBaseline(KEY)
    ct = cipher.encrypt(PLAINTEXT)

    print("\nTest 1: NIST FIPS 197 Encrypt")
    print(f"  Key:      {KEY.hex()}")
    print(f"  Input:    {PLAINTEXT.hex()}")
    print(f"  Expected: {EXPECTED.hex()}")
    print(f"  Got:      {ct.hex()}")

    if ct == EXPECTED:
        print("  Result:   PASS ✓")
    else:
        print("  Result:   FAIL ✗  <-- something is wrong, do not push until fixed")

    # ── Test 2: Encrypt then Decrypt round-trip ───────────────────────────────
    print("\nTest 2: Encrypt → Decrypt Round-Trip")
    pt_recovered = cipher.decrypt(ct)
    print(f"  Ciphertext:       {ct.hex()}")
    print(f"  Decrypted:        {pt_recovered.hex()}")
    print(f"  Matches original: {pt_recovered == PLAINTEXT}")

    if pt_recovered == PLAINTEXT:
        print("  Result:   PASS ✓")
    else:
        print("  Result:   FAIL ✗")

    # ── Test 3: Different keys give different ciphertexts ─────────────────────
    print("\nTest 3: Different Keys → Different Ciphertexts")
    KEY2 = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    ct2  = AESBaseline(KEY2).encrypt(PLAINTEXT)
    print(f"  CT (key1): {ct.hex()}")
    print(f"  CT (key2): {ct2.hex()}")

    if ct != ct2:
        print("  Result:   PASS ✓")
    else:
        print("  Result:   FAIL ✗")

    # ── Test 4: Same key + same plaintext always gives same ciphertext ─────────
    print("\nTest 4: Deterministic Encryption")
    ct_again = AESBaseline(KEY).encrypt(PLAINTEXT)

    if ct_again == ct:
        print("  Result:   PASS ✓")
    else:
        print("  Result:   FAIL ✗")

    # ── Summary ───────────────────────────────────────────────────────────────
    all_pass = (ct == EXPECTED and pt_recovered == PLAINTEXT
                and ct != ct2 and ct_again == ct)
    print("\n" + "=" * 55)
    if all_pass:
        print("All tests PASSED. Ready to push to GitHub.")
    else:
        print("Some tests FAILED. Fix before pushing.")
    print("=" * 55)