from redis import Redis
from redis.commands.json.path import Path

redis = Redis(host="localhost", port=6379, decode_responses=True)

redis.set("name" ,"Akshay")