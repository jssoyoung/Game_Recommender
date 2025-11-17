# This is the imports for my web application
from flask import Flask, render_template, request
import csv, re, os
from collections import Counter
from Games import Games

app = Flask(__name__)

# This function cleans all the extra symbols next to the genres from the csv file
def clean_genre(genre_text):
    if not genre_text:
        return []

    text = re.sub(r'[^a-zA-Z0-9, ]', '', genre_text.lower())
    parts = [p.strip() for p in text.split(',')]
    cleaned = [p for p in parts if p not in ("", "and")]
    return cleaned

# This is used to load the games.csv file
games_list = []
with open("games.csv", encoding="utf-8") as csvFile:
    reader = csv.reader(csvFile)
    next(reader)
    for row in reader:
        games_list.append(Games(
            gameId=row[0], title=row[1], releaseDate=row[2], team=row[3],
            rating=row[4], numListed=row[5], numReviews=row[6], genre=row[7],
            summary=row[8], reviews=row[9], plays=row[10], playing=row[11],
            backlog=row[12], wishlist=row[13]
        ))

# This function is used to count how many games are in each genre for the pie chart
def count_genres():
    counts = {}
    for game in games_list:
        for g in clean_genre(game.genre):
            counts[g.title()] = counts.get(g.title(), 0) + 1
    return counts

@app.route("/", methods=["GET", "POST"])
def home():
    selected_genres = []
    filtered_games = []
    show_chart = True
    heatmap_data = {}

    # POST method used for primary, secondary, and tertiary genres
    if request.method == "POST":
        genre1 = request.form.get("genre1", "").strip().lower()
        genre2 = request.form.get("genre2", "").strip().lower()
        genre3 = request.form.get("genre3", "").strip().lower()
        selected_genres = [g for g in [genre1, genre2, genre3] if g]

        if selected_genres:
            show_chart = False

            # Filters games that contain all selected genres
            filtered_games = [
                g for g in games_list
                if all(genre in clean_genre(g.genre) for genre in selected_genres)
            ]

            # Build correlated genres for heatmap based on all selected genres
            correlated = Counter()
            for g in filtered_games:
                genres = clean_genre(g.genre)
                for genre in genres:
                    if genre not in selected_genres:
                        correlated[genre] += 1
            heatmap_data = dict(correlated)

    # Calculates genre counts for pie chart
    genre_counts = Counter()
    for g in games_list:
        for genre in clean_genre(g.genre):
            genre_counts[genre] += 1

    # Calculates average ratings per genre for the bar graph
    genre_ratings = {}
    for genre in genre_counts:
        genre_games = [
            g for g in games_list
            if genre in clean_genre(g.genre) and g.rating.replace(".", "", 1).isdigit()
        ]
        if genre_games:
            avg_rating = sum(float(g.rating) for g in genre_games) / len(genre_games)
            genre_ratings[genre] = round(avg_rating / 2, 2)

    all_genres = sorted(genre_counts.keys())

    return render_template(
        "index.html",
        genres=all_genres,
        genre_counts=genre_counts,
        genre_avg_rating=genre_ratings,
        filtered_games=filtered_games,
        selected_genres=selected_genres,
        show_chart=show_chart,
        heatmap_data=heatmap_data
    )

@app.route("/game/<game_id>")
def game_detail(game_id):
    game = next((g for g in games_list if g.gameId == game_id), None)
    if not game:
        return "Game not found", 404
    return render_template("game_detail.html", game=game)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)