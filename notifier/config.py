"""What to watch. Edit these values to track another movie, city, dates or theatres."""

# Any format's event code works; the API is queried for all formats of the movie.
EVENT_CODE = "ET00439706"  # Avengers: Doomsday (English 2D)
LANGUAGE = "english"

REGION_CODE = "HYD"
REGION_SLUG = "hyderabad"

DATES = ["20261224", "20261225"]  # YYYYMMDD

# BookMyShow venue code -> name used in notifications
VENUES = {
    "ALUC": "ALLU Cinemas Kokapet",
}

STATE_FILE = "state.json"
