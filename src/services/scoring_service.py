"""Cricket delivery processing and innings state transitions."""

class ScoringService:
    
    def process_delivery(self, innings, delivery):
        
        if innings.is_completed:
            raise ValueError("This innings is already complete.")
        
        if delivery.batsman != innings.striker:
            raise ValueError("Delivery batter must be the current striker.")
        
        if delivery.wicket and delivery.dismissed_batsman not in (innings.striker, innings.non_striker):
            raise ValueError("Dismissed batter must be at the crease.")
        
        if delivery.extra_type == "Wide" and delivery.wicket and delivery.wicket_type not in ("Run out", "Stumped", "Hit wicket"):
            raise ValueError("Only run out, stumped or hit wicket can be recorded on a wide in this app.")
        
        if delivery.extra_type == "No-ball" and delivery.wicket and delivery.wicket_type not in ("Run out",):
            
            raise ValueError("Only run out is supported as a no-ball dismissal in this app.")

        innings.total_runs += delivery.total_runs
        
        if delivery.is_legal: innings.legal_balls += 1
        
        innings.add_delivery(delivery)

        # Completed runs change ends before replacing the dismissed batter.
        if delivery.completed_runs % 2:
            self.rotate_strike(innings)
            
        if delivery.wicket:
            innings.wickets += 1
            innings.replace_batsman(delivery.dismissed_batsman)
            innings.check_all_out()
            
        if delivery.is_legal and innings.legal_balls and innings.legal_balls % 6 == 0 and not innings.is_completed:
            self.rotate_strike(innings)
            
        return innings.get_score()

    @staticmethod
    def rotate_strike(innings):
        innings.striker, innings.non_striker = innings.non_striker, innings.striker

    @staticmethod
    def is_over_complete(innings):
        return innings.legal_balls > 0 and innings.legal_balls % 6 == 0
