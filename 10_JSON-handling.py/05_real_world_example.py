" Write a program to store app configuration "

import json
import os

CONFIG_FILE = "config.json"

DEFAULT_CONFIG = {
    "app_name": "MyApp",
    "version": "1.0.0",
    "debug": False,
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "mydb"
    },
    "max_retries": 3
}


def load_config():
    if not os.path.exists(CONFIG_FILE):
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG
    with open(CONFIG_FILE,"r") as f:
        return json.load(f)
    

def save_config(config):
    with open(CONFIG_FILE,"w") as f:
        json.dump(config, f, indent=4)


def update_config(key, value):
    current_config = load_config()
    current_config[key] = value
    save_config(current_config)
    print(f"config updated: {key}: {value}")

def get_config(key):
    config = load_config
    return config(key, None)


con = load_config()
print(con["app_name"])               # MyApp
print(con["database"]["host"])       # localhost

update_config("debug", True)
update_config("max_retries", 5)

print(get_config("debug"))              # True
print(get_config("max_retries")) 

