movies = [
    {"name": "Usual Suspects", "imdb": 7.0, "category": "Thriller"},
    {"name": "Hitman", "imdb": 6.3, "category": "Action"},
    {"name": "Dark Knight", "imdb": 9.0, "category": "Adventure"},
    {"name": "The Help", "imdb": 8.0, "category": "Drama"},
    {"name": "The Choice", "imdb": 6.2, "category": "Romance"},
    {"name": "Colonia", "imdb": 7.4, "category": "Romance"},
    {"name": "Love", "imdb": 6.0, "category": "Romance"},
    {"name": "Bride Wars", "imdb": 5.4, "category": "Romance"},
    {"name": "AlphaJet", "imdb": 3.2, "category": "War"},
    {"name": "Ringing Crime", "imdb": 4.0, "category": "Crime"},
    {"name": "Joking muck", "imdb": 7.2, "category": "Comedy"},
    {"name": "What is the name", "imdb": 9.2, "category": "Suspense"},
    {"name": "Detective", "imdb": 7.0, "category": "Suspense"},
    {"name": "Exam", "imdb": 4.2, "category": "Thriller"},
    {"name": "We Two", "imdb": 7.2, "category": "Romance"}
]

def is_above_55(movie):
    return movie["imdb"] > 5.5

def high_score_movies(movies):
    return [m for m in movies if m["imdb"] > 5.5]

def movies_by_category(movies, category):
    return [m for m in movies if m["category"].lower() == category.lower()]

def average_imdb(movies):
    return sum(m["imdb"] for m in movies) / len(movies)

def average_imdb_by_category(movies, category):
    category_movies = [m["imdb"] for m in movies if m["category"].lower() == category.lower()]
    if len(category_movies) == 0:
        return None
    return sum(category_movies) / len(category_movies)

if __name__ == "__main__":
    print("1. Is 'Hitman' above 5.5? ->", is_above_55(movies[1]))
    print("\n2. Movies with IMDB > 5.5:")
    for m in high_score_movies(movies):
        print("  -", m["name"], ":", m["imdb"])
    print("\n3. Romance movies:")
    for m in movies_by_category(movies, "Romance"):
        print("  -", m["name"], ":", m["imdb"])
    print("\n4. Average IMDB of all movies:", round(average_imdb(movies), 2))
    print("5. Average IMDB of Romance movies:", round(average_imdb_by_category(movies, "Romance"), 2))
