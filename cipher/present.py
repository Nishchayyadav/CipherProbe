SBOX = [0xC,5,6,0xB,9,0,0xA,0xD,3,0xE,0xF,8,4,7,1,2]

PBOX = [
    0,16,32,48,1,17,33,49,2,18,34,50,3,19,35,51,
    4,20,36,52,5,21,37,53,6,22,38,54,7,23,39,55,
    8,24,40,56,9,25,41,57,10,26,42,58,11,27,43,59,
    12,28,44,60,13,29,45,61,14,30,46,62,15,31,47,63
]


# -------------------------------
# Helper functions
# -------------------------------
def int_to_bits(x, bits):
    return [(x >> i) & 1 for i in range(bits)]

def bits_to_int(bits):
    val = 0
    for i, b in enumerate(bits):
        val |= (b << i)
    return val


# -------------------------------
# S-box layer
# -------------------------------
def sbox_layer(state):
    output = 0
    for i in range(16):
        nibble = (state >> (4 * i)) & 0xF
        output |= SBOX[nibble] << (4 * i)
    return output


# -------------------------------
# P-box layer
# -------------------------------
def pbox_layer(state):
    output = 0
    for i in range(64):
        bit = (state >> i) & 1
        output |= bit << PBOX[i]
    return output


# -------------------------------
# Key schedule (simplified)
# -------------------------------
def update_key(key, round_counter):
    key = ((key << 61) | (key >> 19)) & ((1 << 80) - 1)
    
    sbox_val = SBOX[(key >> 76) & 0xF]
    key = (key & ~(0xF << 76)) | (sbox_val << 76)
    
    key ^= round_counter << 15
    
    return key


# -------------------------------
# Encryption
# -------------------------------
def encrypt_present(plaintext, key, rounds):
    state = plaintext
    
    for r in range(1, rounds + 1):
        round_key = key >> 16
        state ^= round_key
        
        state = sbox_layer(state)
        state = pbox_layer(state)
        
        key = update_key(key, r)
    
    return state


# -------------------------------
# Wrapper for ML
# -------------------------------
def encrypt_present_bits(plaintext_bits, key_tuple, rounds):
    """
    plaintext_bits: 64 bits
    key_tuple: reuse SIMON-style tuple → convert to 80-bit key
    """
    plaintext = bits_to_int(plaintext_bits)
    
    # Convert 4x16-bit → 64-bit → extend to 80-bit
    key_64 = (
        (key_tuple[0] << 48) |
        (key_tuple[1] << 32) |
        (key_tuple[2] << 16) |
        key_tuple[3]
    )
    
    key_80 = key_64 << 16  # pad to 80 bits
    
    ciphertext = encrypt_present(plaintext, key_80, rounds)
    
    return int_to_bits(ciphertext, 64)