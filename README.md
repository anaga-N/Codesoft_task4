# Movie Recommendation System

A small Python program that suggests movies based on the movies you like.

## How it works
It uses **content-based filtering** with basic natural language processing:
1. Each movie has genres and a short description (`movies.csv`).
2. **TF-IDF** (written in plain Python) turns that text into numbers.
3. **Cosine similarity** measures how close each movie is to the ones you pick.
4. The 5 closest matches are shown.

## How to run
Install Python 3, then run:

    python recommend.py

On Mac or Linux, use `python3`.

## Limitations
- Only genres and short descriptions are compared, not actors, directors or ratings.
- The movie list is small and typed by hand.

## Possible improvements
- Add more movies and features.
- Add collaborative filtering using ratings from many users.

## Web version
`app.py` shows the recommender on a web page using Flask.

    pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000. To deploy on Render, use
build command `pip install -r requirements.txt` and start command `gunicorn app:app`.
