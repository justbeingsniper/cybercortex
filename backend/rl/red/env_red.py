class RedEnv:
    def __init__(self, environment):
        self.environment = environment
        self.obs_dim = 3
        self.action_dim = 5
        self.state = {"current_host": None, "compromised": [], "step": 0}
    
    def reset(self):
        self.state = {"current_host": None, "compromised": [], "step": 0}
        return self._get_obs()
    
    def _get_obs(self):
        return [
            float(len(self.environment.hosts)),
            float(len(self.state["compromised"])),
            float(self.state["step"])
        ]
    
    def step(self, action):
        reward = 0.0
        done = False
        
        if action == 0:
            reward = 0.1
        elif action == 1:
            reward = 1.0
            if self.state["current_host"]:
                self.state["compromised"].append(self.state["current_host"])
        elif action == 2:
            reward = 2.0
        elif action == 3:
            reward = 1.5
        elif action == 4:
            reward = 3.0
            done = True
        
        self.state["step"] += 1
        if self.state["step"] >= 50:
            done = True
        
        obs = self._get_obs()
        info = {}
        
        return obs, reward, done, info
