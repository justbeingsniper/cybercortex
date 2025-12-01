import torch
from pathlib import Path
from core.config import settings
from rl.red.policy_red import RedPolicyNet
from rl.blue.policy_blue import BluePolicyNet

def load_policies():
    red_path = Path(settings.RL_MODEL_DIR) / "red_policy_latest.pth"
    blue_path = Path(settings.RL_MODEL_DIR) / "blue_policy_latest.pth"
    
    if not red_path.exists():
        raise FileNotFoundError(f"Red policy weights not found at {red_path}. Train the model first.")
    
    if not blue_path.exists():
        raise FileNotFoundError(f"Blue policy weights not found at {blue_path}. Train the model first.")
    
    red_checkpoint = torch.load(red_path, map_location=torch.device('cpu'))
    blue_checkpoint = torch.load(blue_path, map_location=torch.device('cpu'))
    
    red_obs_dim = red_checkpoint.get("obs_dim", 3)
    red_action_dim = red_checkpoint.get("action_dim", 5)
    blue_obs_dim = blue_checkpoint.get("obs_dim", 4)
    blue_action_dim = blue_checkpoint.get("action_dim", 4)
    
    red_policy = RedPolicyNet(red_obs_dim, red_action_dim)
    blue_policy = BluePolicyNet(blue_obs_dim, blue_action_dim)
    
    red_policy.load_state_dict(red_checkpoint["state_dict"])
    blue_policy.load_state_dict(blue_checkpoint["state_dict"])
    
    red_policy.eval()
    blue_policy.eval()
    
    return red_policy, blue_policy
