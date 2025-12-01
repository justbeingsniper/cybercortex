from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    NEO4J_URI: str = "bolt://neo4j:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "cybercortex123"
    DATA_DIR: str = "data"
    RL_MODEL_DIR: str = "models/rl"
    
    class Config:
        env_file = ".env"

settings = Settings()
