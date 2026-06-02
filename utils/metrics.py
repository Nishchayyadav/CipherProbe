import numpy as np

# Bitwise Accuracy
def bitwise_accuracy(y_true, y_pred):
    """
    Computes overall bitwise accuracy
    """
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    
    correct = (y_true == y_pred).sum()
    total = y_true.size
    
    return correct / total


# Hamming Distance
def hamming_distance(y_true, y_pred):
    """
    Average Hamming distance per sample
    """
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    
    distances = np.sum(y_true != y_pred, axis=1)
    return np.mean(distances)