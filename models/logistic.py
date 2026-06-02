from sklearn.linear_model import LogisticRegression


class LogisticModel:
    def __init__(self):
        self.models = []

    def train(self, X, Y):
        """
        Train one logistic regression per output bit
        """
        self.models = []
        for i in range(Y.shape[1]):
            model = LogisticRegression(max_iter=200)
            model.fit(X, Y[:, i])
            self.models.append(model)

    def predict(self, X):
        preds = []
        for model in self.models:
            preds.append(model.predict(X))
        
        return list(zip(*preds))