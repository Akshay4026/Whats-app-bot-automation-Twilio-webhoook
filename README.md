# Tech stack used :
- Python (FastAPI)
- PostgresSQL
- Redis cache
- Twilio webhook
- 
# Summary :
A simple whats app automated bot which collects the information from users
Used Redis for quick cache lookup with expiring data TLE
Once the converstation completes the whole data along with data in redis inserted to DB

# Bottle necks
Only replies to added whats app user .
Unreliable data collection - Collects what ever the users replies with doesnt rechecks the replies
Limited hardcoded replies . Hence if the users replies with random text at any reply state model doesnt validates and saves even without collecting actual data

