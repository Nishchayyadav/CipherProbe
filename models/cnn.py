import torch
import torch.nn as nn
import torch.optim as optim


class CNN(nn.Module):
    def __init__(self, input_dim, output_dim):
        super().__init__()
        
        self.net = nn.Sequential(
            nn.Conv1d(1, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Conv1d(16, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Flatten(),
            nn.Linear(32 * input_dim, 128), 
            nn.ReLU(),
            nn.Linear(128, output_dim),
            nn.Sigmoid()
        )

    def forward(self, x):
        return self.net(x)


class CNNModel:
    def __init__(self, input_dim, output_dim, epochs=10, lr=0.001):
        self.model = CNN(input_dim, output_dim)
        self.epochs = epochs
        self.lr = lr

    def train(self, X, Y):
        X = torch.tensor(X, dtype=torch.float32).unsqueeze(1)  # (N,1,32)
        Y = torch.tensor(Y, dtype=torch.float32)

        criterion = nn.BCELoss()
        optimizer = optim.Adam(self.model.parameters(), lr=self.lr)

        for _ in range(self.epochs):
            optimizer.zero_grad()
            outputs = self.model(X)
            loss = criterion(outputs, Y)
            loss.backward()
            optimizer.step()

    def predict(self, X):
        X = torch.tensor(X, dtype=torch.float32).unsqueeze(1)
        with torch.no_grad():
            outputs = self.model(X)
        return (outputs.numpy() > 0.5).astype(int)