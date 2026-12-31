"""
Player Model Class Used to get player Details
"""

class Player:
    def __init__(self,name,role,team_name):
        self.name = name
        self.role = role
        self.team_name = team_name
        

    def get_details(self):
        
        return {
            "name":self.name,
            "role":self.role,
            "team_name":self.team_name
        }
        
