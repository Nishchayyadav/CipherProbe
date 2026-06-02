import random
import numpy as np

# Import ciphers
from cipher import encrypt_block_as_bits
from cipher.present import encrypt_present_bits


# -------------------------------
# Generate Random Bit Vectors
# -------------------------------
def generate_random_bits(n_bits):
    return [random.randint(0, 1) for _ in range(n_bits)]


# -------------------------------
# Dataset Generation (SIMON)
# -------------------------------
def generate_simon_dataset(n_samples, key, rounds):
    X = []
    Y = []
    
    for _ in range(n_samples):
        plaintext = generate_random_bits(32)
        ciphertext = encrypt_block_as_bits(plaintext, key, rounds)
        
        X.append(plaintext)
        Y.append(ciphertext)
    
    return np.array(X), np.array(Y)


# -------------------------------
# Dataset Generation (PRESENT)
# -------------------------------
def generate_present_dataset(n_samples, key, rounds):
    X = []
    Y = []
    
    for _ in range(n_samples):
        plaintext = generate_random_bits(64)
        ciphertext = encrypt_present_bits(plaintext, key, rounds)
        
        X.append(plaintext)
        Y.append(ciphertext)
    
    return np.array(X), np.array(Y)


# -------------------------------
# Optional: Partial Output Learning
# -------------------------------
def get_partial_output(Y, output_bits=16):
    return Y[:, -output_bits:]


# -------------------------------
# Main Dataset Interface (IMPORTANT)
# -------------------------------
def generate_dataset(config):
    """
    Central dataset function with:
    - Cipher selection
    - Different key testing
    - Partial output support
    """
    n_samples = config["dataset_size"]
    rounds = config["rounds"]
    cipher = config["cipher"]
    key = config["key"]

    # -------------------------------
    # Different key test
    # -------------------------------
    if config.get("different_key_test", False):
        key_train = key
        key_test = (
            random.getrandbits(16),
            random.getrandbits(16),
            random.getrandbits(16),
            random.getrandbits(16),
        )
    else:
        key_train = key
        key_test = key

    # -------------------------------
    # Generate datasets
    # -------------------------------
    if cipher == "SIMON":
        X_train, Y_train = generate_simon_dataset(n_samples, key_train, rounds)
        X_test, Y_test = generate_simon_dataset(int(n_samples * 0.2), key_test, rounds)

    elif cipher == "PRESENT":
        X_train, Y_train = generate_present_dataset(n_samples, key_train, rounds)
        X_test, Y_test = generate_present_dataset(int(n_samples * 0.2), key_test, rounds)

    else:
        raise ValueError("Unsupported cipher")

    # -------------------------------
    # Partial Output
    # -------------------------------
    if config.get("partial_output", False):
        Y_train = get_partial_output(Y_train, config.get("output_bits", 16))
        Y_test = get_partial_output(Y_test, config.get("output_bits", 16))

    return X_train, X_test, Y_train, Y_test