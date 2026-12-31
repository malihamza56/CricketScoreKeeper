
"""
Delivery Model
Stores information about a single ball delivery.
"""


class Delivery:

    def __init__(self,batsman,bowler,runs=0,extras=0,wicket=False,is_legal=True
    ):

        self.batsman = batsman
        self.bowler = bowler
        self.runs = runs
        self.extras = extras
        self.wicket = wicket
        self.is_legal = is_legal

    def get_details(self):

        return {
            "batsman": self.batsman,
            "bowler": self.bowler,
            "runs": self.runs,
            "extras": self.extras,
            "wicket": self.wicket,
            "is_legal": self.is_legal
        }
