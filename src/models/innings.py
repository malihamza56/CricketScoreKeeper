"""Innings state and batting order."""

class Innings:
    
    def __init__(self, batting_team, bowling_team, striker, non_striker, batting_players):
        
        if len(batting_players) < 2:
            raise ValueError("At least two players are required for an innings.")
        
        if striker == non_striker or striker not in batting_players or non_striker not in batting_players:
            
            raise ValueError("Choose two different registered opening batters.")
        
        self.batting_team, self.bowling_team = batting_team, bowling_team
        
        self.total_runs = self.wickets = self.legal_balls = 0
        
        self.striker, self.non_striker = striker, non_striker
        
        self.current_bowler = None
        
        self.deliveries = []
        
        self.batting_players = list(batting_players)
        
        self.available_players = [p for p in batting_players if p not in (striker, non_striker)]
        
        self.dismissed_players = []
        
        self.is_completed = False

    def add_delivery(self, delivery): 
        self.deliveries.append(delivery)
    
    def get_overs(self): 
        return f"{self.legal_balls // 6}.{self.legal_balls % 6}"
    
    
    def get_score(self):
        return {"runs": self.total_runs, "wickets": self.wickets, "overs": self.get_overs()}


    def replace_batsman(self, dismissed_batsman, new_batsman=None):
        
        if dismissed_batsman not in (self.striker, self.non_striker):
            raise ValueError("Dismissed batter is not currently at the crease.")
        
        if new_batsman is None:
            if not self.available_players:
                self.is_completed = True
                return False
            new_batsman = self.available_players[0]
            
        if new_batsman not in self.available_players:
            raise ValueError("Incoming batter is not available.")
        
        self.available_players.remove(new_batsman)
        self.dismissed_players.append(dismissed_batsman)
        
        if dismissed_batsman == self.striker: self.striker = new_batsman
        
        else: self.non_striker = new_batsman
        
        return True

    def check_all_out(self):
        
        if self.wickets >= len(self.batting_players) - 1:
            self.is_completed = True
            
        return self.is_completed

    def get_innings_details(self):
        return {
            "batting_team": self.batting_team, 
            "bowling_team": self.bowling_team,
            "total_runs": self.total_runs,
            "wickets": self.wickets,
            "overs": self.get_overs(), 
            "striker": self.striker,
            "non_striker": self.non_striker,
            "current_bowler": self.current_bowler,
            "is_completed": self.is_completed,
            "deliveries": [d.get_details() for d in self.deliveries]}
