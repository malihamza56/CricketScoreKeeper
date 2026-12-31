"""Validated model for one cricket delivery."""

class Delivery:
    EXTRA_TYPES = (None, "Wide", "No-ball", "Bye", "Leg-bye")
    WICKET_TYPES = ("Bowled", "Caught", "LBW", "Run out", "Stumped", "Hit wicket")

    def __init__(self, 
    batsman, 
    bowler, 
    runs=0, 
    extras=0, 
    extra_type=None,
    wicket=False, 
    wicket_type=None,
    dismissed_batsman=None,
    is_legal=None):
        
        if not isinstance(runs, int) or isinstance(runs, bool) or runs < 0:
            raise ValueError("Batsman runs must be a non-negative whole number.")
        
        if not isinstance(extras, int) or isinstance(extras, bool) or extras < 0:
            raise ValueError("Extras must be a non-negative whole number.")
        
        if extra_type not in self.EXTRA_TYPES:
            raise ValueError("Invalid extra type.")
        
        if extra_type is None and extras:
            raise ValueError("Choose an extra type when extras are recorded.")
        
        if extra_type in ("Wide", "Bye", "Leg-bye") and runs:
            raise ValueError("Runs off bat must be zero for this extra type.")
        
        if extra_type == "No-ball" and extras < 1:
            raise ValueError("A no-ball must include at least one penalty extra.")
        
        if extra_type == "Wide" and extras < 1:
            raise ValueError("A wide must include at least one penalty extra.")
        
        if wicket and (wicket_type not in self.WICKET_TYPES or not dismissed_batsman):
            raise ValueError("Select a valid dismissal and dismissed batter.")
        
        self.batsman, self.bowler = batsman, bowler
        
        self.runs, self.extras, self.extra_type = runs, extras, extra_type
        
        self.wicket, self.wicket_type = bool(wicket), wicket_type if wicket else None
        
        self.dismissed_batsman = dismissed_batsman if wicket else None
        
        expected_legal = extra_type not in ("Wide", "No-ball")
        if is_legal is not None and bool(is_legal) != expected_legal:
            raise ValueError("Legal-ball status must match the selected extra type.")
        self.is_legal = expected_legal

    @property
    def total_runs(self):
        return self.runs + self.extras

    @property
    def completed_runs(self):
        
        if self.extra_type == "Wide": return max(0, self.extras - 1)
        
        if self.extra_type in ("Bye", "Leg-bye"): return self.extras
        
        return self.runs

    def get_details(self):
        
        return {"batsman": self.batsman,
                "bowler": self.bowler,
                "runs": self.runs,
                "extras": self.extras,
                "extra_type": self.extra_type, 
                "wicket": self.wicket,
                "wicket_type": self.wicket_type, "dismissed_batsman": self.dismissed_batsman,
                "is_legal": self.is_legal,
                "total_runs": self.total_runs}
