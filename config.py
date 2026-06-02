import random

# Key (fixed for training)
def generate_random_key():
    return (
        random.getrandbits(16),
        random.getrandbits(16),
        random.getrandbits(16),
        random.getrandbits(16),
    )


CONFIG = {
    # Cipher
    "cipher": "PRESENT",   # "SIMON" or "PRESENT"

    # Key
    "key": generate_random_key(),
    
    # Dataset
    "dataset_size": 50000,
    
    # Rounds to test
    "rounds_list": [1, 2, 3, 4, 5],
    
    # Models
    "models": ["logistic", "mlp", "cnn", "mine"],
    
    # Optional Features
    
    # Partial output learning
    "partial_output": False,
    "output_bits": 16,
    
    # Train on one key, test on another (handled later in experiments if enabled)
    "different_key_test": False,
}