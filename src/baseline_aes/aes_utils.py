# src/baseline_aes/aes_utils.py


def bytes_to_state(block: bytes) -> list:
    """
    Convert a 16-byte block into a 4x4 AES state matrix.
    AES uses column-major order: bytes fill down each column first.

    Example: block[0] → state[0][0], block[1] → state[1][0], ...
             block[4] → state[0][1], block[5] → state[1][1], ...
    """
    state = [[0] * 4 for _ in range(4)]
    for i in range(16):
        state[i % 4][i // 4] = block[i]
    return state


def state_to_bytes(state: list) -> bytes:
    """
    Convert a 4x4 AES state matrix back into a 16-byte block.
    Reverses bytes_to_state exactly.
    """
    return bytes(state[i % 4][i // 4] for i in range(16))


def gmul(a: int, b: int) -> int:
    """
    Multiply two numbers in Galois Field GF(2^8).
    This is the multiplication used in AES MixColumns.

    The irreducible polynomial for AES is x^8 + x^4 + x^3 + x + 1 = 0x11b.
    When a bit shifts past 8 bits, we XOR with 0x1b to reduce it.
    """
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        hi = a & 0x80          # check if leftmost bit of a is set
        a = (a << 1) & 0xFF    # shift left, keep only 8 bits
        if hi:
            a ^= 0x1b          # reduce modulo the AES polynomial
        b >>= 1
    return p