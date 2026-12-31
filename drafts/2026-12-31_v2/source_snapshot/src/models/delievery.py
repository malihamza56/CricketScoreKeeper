
"""
Delivery Model
Stores information about a single ball delivery.
"""


class Delivery:

    def __init__(
        self,
        batsman,
        bowler,
        runs=0,
        extras=0,
        extra_type=None,
        wicket=False,
        wicket_type=None,
        dismissed_batsman=None,
        is_legal=True
    ):

        self.batsman = batsman
        self.bowler = bowler
        self.runs = runs
        self.extras = extras
        self.extra_type = extra_type
        self.wicket = wicket
        self.wicket_type = wicket_type
        self.dismissed_batsman = dismissed_batsman
        self.is_legal = is_legal

    def get_details(self):

        return {
            "batsman": self.batsman,
            "bowler": self.bowler,
            "runs": self.runs,
            "extras": self.extras,
            "extra_type": self.extra_type,
            "wicket": self.wicket,
            "wicket_type": self.wicket_type,
            "dismissed_batsman": self.dismissed_batsman,
            "is_legal": self.is_legal
        }
