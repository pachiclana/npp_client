import spotipy
import os
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyClientCredentials
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

load_dotenv()

auth_manager = SpotifyClientCredentials()
sp = spotipy.Spotify(auth_manager=auth_manager)

# tracks = sp.playlist_items(os.getenv('DOWNLOAD_LIST')) #ToDownload
tracks = sp.playlist_items(os.getenv('BBC_LIST')) #BBC

while tracks:
    for i, item in enumerate(tracks['items']):
        track = item['track']
        print(f"{ i + 1 + tracks['offset']}. {', '.join([artist['name'] for artist in track['artists']])} – {track['name']}")
    if tracks['next']:
        tracks = sp.next(tracks)
    else:
        tracks = None
