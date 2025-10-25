from flask import Flask, request, jsonify
import pickle
import requests
import pandas as pd
import os
import gdown
from dotenv import load_dotenv


load_dotenv()

app = Flask(__name__)

TMDB_API_KEY = os.getenv("TMDB_API_KEY")
MOVIE_LIST_ID = os.getenv("MOVIE_LIST_ID")
SIMILARITY_ID = os.getenv("SIMILARITY_ID")

os.makedirs('model', exist_ok=True)
MOVIE_PATH = 'model/movie_list.pkl'
SIMILARITY_PATH = 'model/similarity.pkl'


def download_from_drive(file_id, dest_path):
    if not os.path.exists(dest_path):
        print(f"📥 Downloading {dest_path} from Google Drive...")
        url = f"https://drive.google.com/uc?id={file_id}"
        gdown.download(url, dest_path, quiet=False)
    else:
        print(f"✅ {dest_path} already exists. Skipping download.")

download_from_drive(MOVIE_LIST_ID, MOVIE_PATH)
download_from_drive(SIMILARITY_ID, SIMILARITY_PATH)


print("🔍 Loading models...")
movies = pickle.load(open(MOVIE_PATH, 'rb'))
similarity = pickle.load(open(SIMILARITY_PATH, 'rb'))
print("✅ Models loaded successfully!")


def fetch_poster(movie_id):
    if not TMDB_API_KEY:
        return ""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
    response = requests.get(url)
    data = response.json()
    poster_path = data.get('poster_path')
    if poster_path:
        return f"https://image.tmdb.org/t/p/w500/{poster_path}"
    else:
        return ""


def recommend(movie):
    if movie not in movies['title'].values:
        return [], []

    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    recommended_movie_names = []
    recommended_movie_posters = []

    for i in distances[1:6]:  
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_names.append(movies.iloc[i[0]].title)
        recommended_movie_posters.append(fetch_poster(movie_id))

    return recommended_movie_names, recommended_movie_posters


@app.route('/')
def home():
    return jsonify({"message": "🎬 Welcome to the Movie Recommendation API!"})


@app.route('/recommend', methods=['GET'])
def get_recommendations():
    movie_name = request.args.get('movie')
    if not movie_name:
        return jsonify({"error": "Please provide a movie name using ?movie= parameter"}), 400

    recommended_names, recommended_posters = recommend(movie_name)
    if not recommended_names:
        return jsonify({"error": "Movie not found in database"}), 404

    return jsonify({
        "recommended_movies": recommended_names,
        "posters": recommended_posters
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
