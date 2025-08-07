import pandas as pd
import random
import uuid
from datetime import datetime, timedelta

df_tracks = pd.read_csv('spotify_tracks.csv')

num_users = 1000
num_logs = 100000

users = [str(uuid.uuid4()) for _ in range(num_users)]

logs = []

for _ in range(num_logs):
    user_id = random.choice(users)
    track = df_tracks.sample(1).iloc[0]
    timestamp = datetime.now() - timedelta(minutes=random.randint(0, 100000))
    device = random.choice(['Mobile', 'Desktop', 'Tablet'])
    action = random.choice(['play', 'skip', 'repeat'])
    listened_seconds = random.randint(10, track['duration_ms'] // 1000)

    logs.append({
        'user_id': user_id,
        'track_id': track['id'],
        'track_name': track['name'],
        'artist': track['artist'],
        'timestamp': timestamp,
        'device': device,
        'action': action,
        'listened_seconds': listened_seconds
    })

df_logs = pd.DataFrame(logs)
df_logs.to_csv('spotify_logs_synthetic.csv', index=False)
print(df_logs.head())
