"""Web page for the movie recommender."""
from flask import Flask, render_template_string, request

from recommend import load_movies, recommend

app = Flask(__name__)
movies = load_movies()

PAGE = """
<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Movie Recommender</title>
<style>
  body { font-family: sans-serif; max-width: 500px; margin: 30px auto; padding: 0 12px; }
  label { display: block; padding: 3px 0; }
  button { padding: 8px 16px; margin-top: 10px; }
</style>
<h2>Movie Recommender</h2>
<p>Tick the movies you like.</p>
<form method="post">
  {% for movie in movies %}
  <label>
    <input type="checkbox" name="liked" value="{{ loop.index0 }}"
      {% if loop.index0 in liked %}checked{% endif %}> {{ movie.title }}
  </label>
  {% endfor %}
  <button>Recommend</button>
</form>
{% if results %}
<h3>You may also enjoy</h3>
<ol>
  {% for title, score in results %}
  <li>{{ title }} (similarity {{ "%.2f"|format(score) }})</li>
  {% endfor %}
</ol>
{% elif asked %}
<p>Please tick at least one movie.</p>
{% endif %}
"""


@app.route("/", methods=["GET", "POST"])
def home():
    liked = [int(value) for value in request.form.getlist("liked")
             if value.isdecimal() and int(value) < len(movies)]
    results = recommend(liked, movies) if liked else []
    return render_template_string(PAGE, movies=movies, liked=liked,
                                  results=results,
                                  asked=request.method == "POST")


if __name__ == "__main__":
    app.run()
