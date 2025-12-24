from utils.redisClient import redis
from redis.commands.json.path import Path

def getState(num: str):
    key = f"user:{num}"
    data = redis.json().get(key)
    return data   # returns dict or None


def setState(num: str, data: dict):
    key = f"user:{num}"
    redis.json().set(key, Path.root_path(), data)
    return True


def delState(num: str):
    key = f"user:{num}"
    redis.delete(key) 
    return True
 