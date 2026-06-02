from data import generate_dataset
from models import LogisticModel, MLPModel, CNNModel, MINEModel

from utils import bitwise_accuracy, hamming_distance


# -------------------------------
# Model Factory
# -------------------------------
def get_model(model_name, output_dim, X_dim=None):
    if model_name == "logistic":
        return LogisticModel()
    
    elif model_name == "mlp":
        return MLPModel(input_dim=X_dim, output_dim=output_dim)
    
    elif model_name == "cnn":
        return CNNModel(input_dim=X_dim, output_dim=output_dim)
    
    elif model_name == "mine":
        total_dim = X_dim + output_dim
        return MINEModel(input_dim=total_dim)

    else:
        raise ValueError("Unknown model")

# -------------------------------
# Single Experiment Run
# -------------------------------
def run_single_experiment(config, rounds, model_name):
    print(f"\nRunning: r={rounds}, model={model_name}")
    
    config["rounds"] = rounds
    
    # Generate dataset
    X_train, X_test, Y_train, Y_test = generate_dataset(config)
    
    output_dim = Y_train.shape[1]
    
    # Initialize model
    X_dim = X_train.shape[1]
    model = get_model(model_name, output_dim, X_dim)
    
    # -------------------------------
    # Special case: MINE
    # -------------------------------
    if model_name == "mine":
        model.train(X_train, Y_train)
        mi_value = model.get_mi()

        return {
            "rounds": rounds,
            "model": model_name,
            "bitwise_acc": None,
            "hamming_dist": None,
            "mi": mi_value
        }

    # -------------------------------
    # Normal models
    # -------------------------------
    model.train(X_train, Y_train)
    Y_pred = model.predict(X_test)
    
    # Metrics
    acc = bitwise_accuracy(Y_test, Y_pred)
    hd = hamming_distance(Y_test, Y_pred)
    
    return {
        "rounds": rounds,
        "model": model_name,
        "bitwise_acc": acc,
        "hamming_dist": hd,
        "mi": None
    }


# -------------------------------
# Full Experiment Loop
# -------------------------------
def run_all_experiments(config):
    results = []
    
    rounds_list = config["rounds_list"]
    models = config["models"]
    
    for r in rounds_list:
        for model_name in models:
            result = run_single_experiment(config, r, model_name)
            results.append(result)
    
    return results


# -------------------------------
# Pretty Print Results
# -------------------------------
def print_results(results):
    print("\n===== RESULTS =====")
    
    for res in results:
        r = res["rounds"]
        model = res["model"]
        acc = res["bitwise_acc"]
        hd = res["hamming_dist"]
        mi = res.get("mi")

        if model == "mine":
            print(f"r={r} | {model} | MI={mi:.4f}")
        else:
            print(f"r={r} | {model} | Acc={acc:.4f} | HD={hd:.4f}")


# -------------------------------
# Convert to Dict (for plotting)
# -------------------------------
def organize_results(results):
    organized = {}
    
    for res in results:
        model = res["model"]
        r = res["rounds"]
        
        if model not in organized:
            organized[model] = {
                "rounds": [],
                "accuracy": [],
                "hamming": [],
                "mi": []
            }
        
        organized[model]["rounds"].append(r)
        organized[model]["accuracy"].append(res.get("bitwise_acc"))
        organized[model]["hamming"].append(res.get("hamming_dist"))
        organized[model]["mi"].append(res.get("mi"))
    
    return organized