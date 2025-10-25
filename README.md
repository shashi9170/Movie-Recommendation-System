# 🎬 Movie Recommendation System

A **Movie Recommendation System** that suggests movies based on the selected movie using a **content-based similarity model**. The backend is powered by **Flask** and the frontend is built using **React**. Movie posters are fetched dynamically from **TMDB API**.

---

## 🌟 Features

- Search for a movie from a dropdown or type to search.
- Get **top 5 similar movie recommendations**.
- Display **movie posters** along with recommendations.
- Fully functional **API** for integration with any frontend.

---

## 🧠 Model

- The system uses a **content-based similarity model**.
- `similarity.pkl` contains the **precomputed cosine similarity matrix** between movies.
- `movie_list.pkl` contains **movie metadata** including title and TMDB IDs.
- Recommendations are computed based on similarity scores.

> **Note:** Model files are hosted on **Google Drive** and dynamically downloaded when the backend starts, so you don’t need to store large files in Git.

---

## ⚙️ Backend (Flask)

- **Language:** Python 3.12+
- **Libraries:** Flask, requests, pandas, scikit-learn, numpy, python-dotenv, gdown
- **Environment variables:**

  ```bash
  TMDB_API_KEY=your_tmdb_api_key
  MOVIE_LIST_ID=your_google_drive_movie_list_file_id
  SIMILARITY_ID=your_google_drive_similarity_file_id
