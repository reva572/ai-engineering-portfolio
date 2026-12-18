"""Recommend fictional movies by genre overlap with a favorite."""
import argparse

MOVIES = {
    "Moon Signal": {"space", "mystery", "adventure"},
    "Silent Orbit": {"space", "mystery"},
    "Red Dunes": {"space", "adventure", "survival"},
    "The Last Map": {"adventure", "history"},
    "Midnight Archive": {"mystery", "history"},
    "Sunday Kitchen": {"food", "comedy"},
}


def recommend(favorite):
    tags = MOVIES[favorite]
    suggestions = []
    for title, candidate in MOVIES.items():
        shared = tags & candidate
        if title != favorite and shared:
            score = len(shared) / len(tags | candidate)
            suggestions.append((title, score, sorted(shared)))
    return sorted(suggestions, key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("favorite", choices=sorted(MOVIES))
    results = recommend(parser.parse_args().favorite)
    for title, score, shared in results[:3]:
        print(f"{title} ({score:.0%} genre overlap): {', '.join(shared)}")
    if not results:
        print("No other movie in this catalog shares a genre with your favorite.")
