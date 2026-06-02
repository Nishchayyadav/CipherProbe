import torch
import torch.nn as nn
import torch.optim as optim


class MINE(nn.Module):
    def __init__(self, input_dim):
        super().__init__()
        
        self.net = nn.Sequential(
            nn.Linear(input_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 1)
        )

    def forward(self, x, y):
        xy = torch.cat([x, y], dim=1)
        return self.net(xy)


class MINEModel:
    def __init__(self, input_dim=32, epochs=10, lr=0.001):
        self.model = MINE(input_dim)
        self.epochs = epochs
        self.lr = lr
        self.mi_estimate = None

    def train(self, X, Y):
        X = torch.tensor(X, dtype=torch.float32)
        Y = torch.tensor(Y, dtype=torch.float32)

        optimizer = optim.Adam(self.model.parameters(), lr=self.lr)

        for _ in range(self.epochs):
            # Joint distribution
            joint = self.model(X, Y).mean()

            # Marginal (shuffle Y)
            Y_shuffle = Y[torch.randperm(Y.size(0))]
            marginal = torch.exp(self.model(X, Y_shuffle)).mean()

            loss = -(joint - torch.log(marginal))

            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

        # Store MI estimate
        self.mi_estimate = (joint - torch.log(marginal)).item()

    def predict(self, X):
        """
        Not applicable for MINE
        """
        return None

    def get_mi(self):
        return self.mi_estimate