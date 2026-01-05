import yaml

class AppConfig:
    def __init__(self, path="config.yaml"):
        with open(path, "r") as f:
            self.raw = yaml.safe_load(f)

    def get(self, *keys, default=None):
        data = self.raw
        for key in keys:
            data = data.get(key, {})
        return data if data else default

config = AppConfig()
