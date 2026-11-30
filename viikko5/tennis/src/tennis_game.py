class TennisGame:
    SCORES = ["Love", "Fifteen", "Thirty", "Forty"]

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.p1_score = 0
        self.p2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.p1_score += 1
        else:
            self.p2_score += 1

    def get_score(self):
        if self.p1_score == self.p2_score:
            return f"{self.SCORES[self.p1_score]}-All" if self.p1_score < 3 else "Deuce"

        if self.p1_score >= 4 or self.p2_score >= 4:
            diff = self.p1_score - self.p2_score
            leader = self.player1_name if diff > 0 else self.player2_name
            return f"Advantage {leader}" if abs(diff) == 1 else f"Win for {leader}"

        return f"{self.SCORES[self.p1_score]}-{self.SCORES[self.p2_score]}"
