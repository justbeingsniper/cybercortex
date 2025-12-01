class BlueEnv:
    def __init__(self, environment):
        self.environment = environment
        self.obs_dim = 4
        self.action_dim = 4
        self.state = {"alerts": [], "blocks": [], "step": 0}
    
    def reset(self):
        self.state = {"alerts": [], "blocks": [], "step": 0}
        return self._get_obs()
    
    def _get_obs(self):
        return [
            float(len(self.environment.hosts)),
            float(len(self.state["alerts"])),
            0.0,
            float(self.state["step"])
        ]
    
    def step(self, action):
        reward = 0.0
        done = False
        
        if action == 0:
            reward = 0.5
            self.state["alerts"].append(f"alert_{self.state['step']}")
        elif action == 1:
            reward = 1.0
            self.state["blocks"].append(f"block_{self.state['step']}")
        elif action == 2:
            reward = 1.5
        elif action == 3:
            reward = 0.8
        
        self.state["step"] += 1
        if self.state["step"] >= 50:
            done = True
        
        obs = self._get_obs()
        info = {}
        
        return obs, reward, done, info
