"""Innings completion and limited-overs / four-innings Test result helpers."""

class MatchResultService:
    
    def check_innings_completion(self, innings, max_overs=None):
        
        if innings.check_all_out(): return True
        
        if max_overs is not None and innings.legal_balls >= max_overs * 6:
            innings.is_completed = True
            
            
        return innings.is_completed

    @staticmethod
    def get_target(first_innings):
        return first_innings.total_runs + 1

    def check_target(self, innings, target):
        
        if innings.total_runs >= target: innings.is_completed = True
        return innings.is_completed

    def calculate_limited_overs_result(self, first, second):
        
        if not first.is_completed or not second.is_completed:
            raise ValueError("Both innings must be completed before calculating the result.")
        
        if second.total_runs > first.total_runs:
            margin = len(second.batting_players) - 1 - second.wickets
            
            return {
                "winner": second.batting_team,
                "result": f"{second.batting_team} won by {margin} wickets.", 
                "margin": margin,
                "margin_type": "wickets"}
        
        if first.total_runs > second.total_runs:
            margin = first.total_runs - second.total_runs
            
            return {
                "winner": first.batting_team, 
                "result": f"{first.batting_team} won by {margin} runs.",
                "margin": margin, 
                "margin_type": "runs"}
            
        return {
            "winner": None, 
            "result": "Match Tied.", 
            "margin": 0, 
            "margin_type": "tie"
            }


    def calculate_test_result(self, innings_list, team_a, team_b):
        
        if len(innings_list) != 4 or not all(i.is_completed for i in innings_list):
            raise ValueError("A Test result requires four completed innings in this V3 version")
        
        first, second, third, fourth = innings_list
        
        if first.batting_team != third.batting_team or second.batting_team != fourth.batting_team:
            raise ValueError("Test innings order must alternate teams A, B, A, B.")
        
        target = first.total_runs + third.total_runs - second.total_runs + 1
        
        chase_score = fourth.total_runs
        
        if chase_score >= target:
            
            remaining = len(fourth.batting_players) - 1 - fourth.wickets
            winner = fourth.batting_team
            return {
                "winner": winner, 
                "result": f"{winner} won by {remaining} wickets.", 
                "target": target,
                "margin": remaining,
                "margin_type": "wickets"
                }
            
        if fourth.wickets >= len(fourth.batting_players) - 1:
            
            margin = target - 1 - chase_score
            winner = third.batting_team
            return {
                "winner": winner,
                "result": f"{winner} won by {margin} runs.", 
                "target": target,
                "margin": margin, 
                "margin_type": "runs"
                    }
            
        return {
            "winner": None, 
            "result": "Match drawn.", 
            "target": target, "margin": 0, 
            "margin_type": "draw"
            }
