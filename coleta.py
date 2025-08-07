import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import pandas as pd

CLIENT_ID = '6734c0cce7024a8196b0c679473049db'
CLIENT_SECRET = 'f46c38a1dbb148febe7edc4dd632dcf2'

auth_manager = SpotifyClientCredentials(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET
)
sp = spotipy.Spotify(auth_manager=auth_manager)

playlist_id = '37i9dQZF1DXcBWIGoYBM5M'  # Top 50 Global

results = sp.playlist_tracks(playlist_id)

tracks = []
for item in results['items']:
    track = item['track']
    tracks.append({
        'id': track['id'],
        'name': track['name'],
        'artist': track['artists'][0]['name'],
        'popularity': track['popularity'],
        'duration_ms': track['duration_ms'],
        'explicit': track['explicit']
    })

df = pd.DataFrame(tracks)
df.to_csv('spotify_tracks.csv', index=False)
print(df.head())

