import torch
import torch.nn as nn
import numpy as np

class BluePolicyNet(nn.Module):
    def __init__(self, obs_dim: int, action_dim: int, hidden_dim: int = 128):
        super(BluePolicyNet, self).__init__()
        self.obs_dim = obs_dim
        self.action_dim = action_dim
        
        self.network = nn.Sequential(
            nn.Linear(obs_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, action_dim)
        )
    
    def forward(self, x):
        return self.network(x)
    
    def select_action(self, obs, deterministic=True):
        if not isinstance(obs, torch.Tensor):
            obs = torch.FloatTensor(obs).unsqueeze(0)
        
        with torch.no_grad():
            logits = self.forward(obs)
            
            if deterministic:
                action = torch.argmax(logits, dim=-1).item()
            else:
                probs = torch.softmax(logits, dim=-1)
                action = torch.multinomial(probs, 1).item()
        
        return action
