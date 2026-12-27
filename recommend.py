"""Simple movie recommender using content-based filtering."""
import csv
import math
from pathlib import Path

STOP_WORDS = {"a", "an", "and", "the", "of", "in", "on", "to", "up"}


def load_movies():
    """Read movies.csv into a list of rows."""
    path = Path(__file__).with_name("movies.csv")
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def tf_idf(movies):
    """Turn each movie's text into numbers: {word: weight}.

    A word gets more weight if it appears often in this movie
    and rarely in other movies.
    """
    documents = []
    for movie in movies:
        text = movie["genres"].replace("|", " ") + " " + movie["description"]
        words = [w for w in text.lower().split() if w not in STOP_WORDS]
        documents.append(words)

    vectors = []
    for words in documents:
        vector = {}
        for word in set(words):
            used_in = sum(word in other for other in documents)
            idf = math.log((1 + len(documents)) / (1 + used_in)) + 1
            vector[word] = words.count(word) * idf
        vectors.append(vector)
    return vectors


def cosine_similarity(a, b):
    """0 means nothing in common, 1 means identical."""
    dot = sum(weight * b.get(word, 0) for word, weight in a.items())
    length_a = math.sqrt(sum(w ** 2 for w in a.values()))
    length_b = math.sqrt(sum(w ** 2 for w in b.values()))
    if length_a == 0 or length_b == 0:
        return 0
    return dot / (length_a * length_b)


def recommend(liked, movies, top_n=5):
    """Return the movies most similar to the ones the user likes.

    liked is a list of row numbers, starting from 0.
    """
    vectors = tf_idf(movies)
    results = []
    for i, movie in enumerate(movies):
        if i in liked:
            continue
        score = sum(cosine_similarity(vectors[j], vectors[i])
                    for j in liked) / len(liked)
        if score > 0:
            results.append((movie["title"], score))
    results.sort(key=lambda item: item[1], reverse=True)
    return results[:top_n]


def main():
    movies = load_movies()
    titles = [movie["title"] for movie in movies]

    print("Movies:")
    for number, title in enumerate(titles, start=1):
        print(f"{number:2}. {title}")

    answer = input("\nType the numbers of movies you like (example: 1,7): ")
    liked = []
    for part in answer.split(","):
        part = part.strip()
        if part.isdecimal() and 1 <= int(part) <= len(titles):
            liked.append(int(part) - 1)

    if not liked:
        print("No valid numbers entered. Please run the program again.")
        return

    print("\nYou like:", ", ".join(titles[i] for i in liked))
    print("\nYou may also enjoy:")
    for title, score in recommend(liked, movies):
        print(f"- {title} (similarity {score:.2f})")


if __name__ == "__main__":
    main()
