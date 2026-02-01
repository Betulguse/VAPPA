import os

env = os.getenv('APP_ENV', 'development')



class ConfigManager:    
    def __init__(self):
        self.config = self.load_config()


    def load_config(self):
        OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', 'default_openai_key')
        