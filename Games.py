# This is the Game Class

class Games:
    def __init__(self, gameId, title, releaseDate, team, rating, numListed, numReviews, genre, summary, reviews, plays, playing, backlog, wishlist):
        self.gameId = gameId
        self.title = title
        self.releaseDate = releaseDate
        self.team = team
        self.rating = rating
        self.numListed = numListed
        self.numReviews = numReviews
        self.genre = genre
        self.summary = summary
        self.reviews = reviews
        self.plays = plays
        self.playing = playing
        self.backlog = backlog
        self.wishlist = wishlist
