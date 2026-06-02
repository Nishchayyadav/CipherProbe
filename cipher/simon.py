# SIMON32/64 parameters
WORD_SIZE = 16
MASK_VAL = 2**WORD_SIZE - 1

# z0 sequence (used in key schedule)
Z_SEQ = [
    1,1,1,1,1,0,1,0,0,1,0,1,1,0,0,0,
    0,1,1,0,1,1,1,1,0,0,1,0,1,0,0,0,
    1,0,1,1,0,1,1,1,1,1,0,0,0,1,0,1,
    1,0,0,0,1,1,0,1,0,0,1,1,1,0,1,0,
    1,1,0,0
]

def left_rotate(x, r):
    return ((x << r) & MASK_VAL) | (x >> (WORD_SIZE - r))

def right_rotate(x, r):
    return (x >> r) | ((x << (WORD_SIZE - r)) & MASK_VAL)


# -------------------------------
# Key Schedule
# -------------------------------
def expand_key(key, rounds):
    """
    key: tuple of 4 words (16-bit each)
    rounds: number of rounds
    """
    m = 4
    k = list(key)
    
    for i in range(m, rounds):
        tmp = right_rotate(k[i-1], 3)
        tmp ^= k[i-3]
        tmp ^= right_rotate(tmp, 1)
        
        z_val = Z_SEQ[(i - m) % len(Z_SEQ)]
        new_k = (~k[i-m] ^ tmp ^ z_val ^ 3) & MASK_VAL
        k.append(new_k)
    
    return k


# -------------------------------
# Round Function
# -------------------------------
def simon_round(left, right, k):
    tmp = (left_rotate(left, 1) & left_rotate(left, 8)) ^ left_rotate(left, 2)
    new_left = right ^ tmp ^ k
    new_right = left
    return new_left, new_right


# -------------------------------
# Encryption
# -------------------------------
def encrypt(plaintext, key, rounds):
    """
    plaintext: tuple (left, right) each 16-bit
    key: tuple of 4 words (16-bit each)
    rounds: number of rounds
    """
    left, right = plaintext
    round_keys = expand_key(key, rounds)
    
    for i in range(rounds):
        left, right = simon_round(left, right, round_keys[i])
    
    return left, right


# -------------------------------
# Helper: Convert integer ↔ bit list
# -------------------------------
def int_to_bits(x, bits=16):
    return [(x >> i) & 1 for i in range(bits)]

def bits_to_int(bits):
    val = 0
    for i, b in enumerate(bits):
        val |= (b << i)
    return val


# -------------------------------
# Wrapper for ML (important)
# -------------------------------
def encrypt_block_as_bits(plaintext_bits, key, rounds):
    """
    plaintext_bits: list of 32 bits
    returns: list of 32 bits (ciphertext)
    """
    left = bits_to_int(plaintext_bits[:16])
    right = bits_to_int(plaintext_bits[16:])
    
    c_left, c_right = encrypt((left, right), key, rounds)
    
    return int_to_bits(c_left, 16) + int_to_bits(c_right, 16)