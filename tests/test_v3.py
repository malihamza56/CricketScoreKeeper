import tempfile
import unittest
from pathlib import Path
from src.models.player import Player
from src.models.match import Match
from src.models.delivery import Delivery
from src.models.innings import Innings
from src.services.match_setup_service import MatchSetupService
from src.services.player_registration_service import PlayerRegistrationService
from src.services.scoring_service import ScoringService
from src.services.match_result_service import MatchResultService
from src.storage.repository import MatchRepository
from src.analytics.analysis import analyse_innings, cumulative_runs_by_over

class V3Tests(unittest.TestCase):
    def setUp(self):
        self.players=[f"P{i}" for i in range(1,5)]
        self.inn=Innings("A","B","P1","P2",self.players)
        self.scorer=ScoringService()

    def test_setup_test_overs_optional_and_custom(self):
        svc=MatchSetupService()
        self.assertEqual(svc.create_match("A","B","Test",None).overs,None)
        self.assertEqual(svc.create_match("A","B","Custom Overs",7).overs,7)
        with self.assertRaises(ValueError):svc.create_match("A","A","T20 International",20)

    def test_legal_and_illegal_delivery_ball_count(self):
        self.scorer.process_delivery(self.inn,Delivery("P1","P3",0,1,"Wide"))
        self.assertEqual(self.inn.legal_balls,0)
        self.assertEqual(self.inn.total_runs,1)
        self.scorer.process_delivery(self.inn,Delivery("P1","P3",0,1,"Bye"))
        self.assertEqual(self.inn.legal_balls,1)
        self.assertEqual(self.inn.total_runs,2)

    def test_odd_run_rotates_strike(self):
        self.scorer.process_delivery(self.inn,Delivery("P1","P3",1))
        self.assertEqual((self.inn.striker,self.inn.non_striker),("P2","P1"))

    def test_over_end_rotates_after_six_legal_balls(self):
        for n in range(6):
            self.scorer.process_delivery(self.inn,Delivery(self.inn.striker,"P3",0))
        self.assertEqual(self.inn.legal_balls,6)
        self.assertEqual((self.inn.striker,self.inn.non_striker),("P2","P1"))

    def test_wicket_replaces_selected_batter(self):
        self.scorer.process_delivery(self.inn,Delivery("P1","P3",0,0,None,True,"Bowled","P1"))
        self.assertEqual(self.inn.striker,"P3")
        self.assertEqual(self.inn.wickets,1)

    def test_wide_wicket_restriction(self):
        with self.assertRaises(ValueError):
            self.scorer.process_delivery(self.inn,Delivery("P1","P3",0,1,"Wide",True,"Bowled","P1"))

    def test_wide_cannot_be_marked_legal(self):
        with self.assertRaises(ValueError):
            Delivery("P1","P3",0,1,"Wide",is_legal=True)

    def test_innings_overs_limit_completion(self):
        innings=Innings("A","B","P1","P2",self.players)
        for _ in range(6):
            self.scorer.process_delivery(innings,Delivery(innings.striker,"P3",0))
        self.assertTrue(MatchResultService().check_innings_completion(innings,1))

    def test_match_result_limited_overs(self):
        a=Innings("A","B","P1","P2",self.players); b=Innings("B","A","P1","P2",self.players)
        a.total_runs=100; b.total_runs=90; a.is_completed=b.is_completed=True
        self.assertEqual(MatchResultService().calculate_limited_overs_result(a,b)["margin"],10)

    def test_target_reached_completes_chasing_innings(self):
        chase=Innings("B","A","P1","P2",self.players)
        chase.total_runs=151
        self.assertTrue(MatchResultService().check_target(chase,151))
        self.assertTrue(chase.is_completed)

    def test_test_result_four_innings(self):
        a1=Innings("A","B","P1","P2",self.players); b1=Innings("B","A","P1","P2",self.players)
        a2=Innings("A","B","P1","P2",self.players); b2=Innings("B","A","P1","P2",self.players)
        a1.total_runs=200;b1.total_runs=150;a2.total_runs=100;b2.total_runs=100;b2.wickets=3
        for x in (a1,b1,a2,b2):x.is_completed=True
        result=MatchResultService().calculate_test_result([a1,b1,a2,b2],"A","B")
        self.assertEqual(result["target"],151)
        self.assertEqual(result["winner"],"A")

    def test_repository_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            repo=MatchRepository(Path(d))
            repo.save({"team_a":"A","team_b":"B"})
            self.assertEqual(repo.all()[0]["team_a"],"A")


    def test_repository_update_and_delete(self):
        with tempfile.TemporaryDirectory() as d:
            repo = MatchRepository(Path(d))
            saved = repo.save({"team_a": "A", "team_b": "B"})
            repo.update(saved["match_id"], {"team_a": "Alpha"})
            self.assertEqual(repo.all()[0]["team_a"], "Alpha")
            repo.delete(saved["match_id"])
            self.assertEqual(repo.all(), [])

    def test_pandas_filter_group_and_numpy_summary(self):
        records = [{"match_id": "M1", "team_a": "Alpha", "team_b": "Beta", "format": "T20 International",
                    "innings": [{"batting_team": "Alpha", "total_runs": 100, "wickets": 4, "overs": "20.0"},
                                {"batting_team": "Beta", "total_runs": 80, "wickets": 8, "overs": "20.0"}]}]
        frame, grouped, summary = analyse_innings(records, "Alpha", "All")
        self.assertEqual(len(frame), 2)
        self.assertEqual(int(grouped.iloc[0]["match_innings"]), 2)
        self.assertEqual(summary["median_runs"], 90.0)
        self.assertEqual(summary["percentile_90"], 98.0)

    def test_cumulative_runs_by_over(self):
        innings = {"deliveries": [
            {"runs": 1, "extras": 0, "is_legal": True},
            {"runs": 2, "extras": 0, "is_legal": True},
            {"runs": 0, "extras": 1, "is_legal": False},
            {"runs": 3, "extras": 0, "is_legal": True},
            {"runs": 0, "extras": 0, "is_legal": True},
            {"runs": 1, "extras": 0, "is_legal": True},
            {"runs": 0, "extras": 0, "is_legal": True},
            {"runs": 4, "extras": 0, "is_legal": True},
        ]}
        self.assertEqual(cumulative_runs_by_over(innings), [(1, 8), (2, 12)])


    def test_repository_keeps_full_record_in_csv(self):
        for _ in range(3):
            self.scorer.process_delivery(self.inn,Delivery(self.inn.striker,"P3",1))
        record={"format":"Test","overs_limit":None,"team_a":"A, \"X\"","team_b":"B",
                "toss_winner":"B","toss_decision":"Bat","status":"Completed",
                "players":{"B":[{"name":"P1","role":"Batter","team_name":"B"}]},
                "innings":[self.inn.get_innings_details()],
                "result":{"winner":None,"result":"Match Tied.","margin":0,"margin_type":"tie"}}
        with tempfile.TemporaryDirectory() as d:
            saved=MatchRepository(Path(d)).save(record)
            self.assertEqual(MatchRepository(Path(d)).all(),[saved])
            self.assertTrue((Path(d)/"deliveries.csv").exists())

if __name__=="__main__":unittest.main()
