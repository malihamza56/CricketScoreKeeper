"""Cricket League Scorekeeper V3 - connected Tkinter application."""
from __future__ import annotations
import csv
import copy
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
from src.configs.const import *
from src.models.innings import Innings
from src.models.delivery import Delivery
from src.services.match_setup_service import MatchSetupService
from src.services.player_registration_service import PlayerRegistrationService
from src.services.scoring_service import ScoringService
from src.services.match_result_service import MatchResultService
from src.storage.repository import MatchRepository
from src.analytics.analysis import analyse_innings, cumulative_runs_by_over
from src.reports.charts import cumulative_runs_figure


class ScoreKeeperApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Cricket League Scorekeeper | V3")
        self.root.geometry("1280x820")
        self.root.minsize(1020, 680)
        self.root.configure(bg=BG)
        self.root.protocol("WM_DELETE_WINDOW", self.confirm_exit)
        self.setup_service = MatchSetupService()
        self.player_service = PlayerRegistrationService()
        self.scoring_service = ScoringService()
        self.result_service = MatchResultService()
        self.repository = MatchRepository()
        self.match = None
        self.match_setup = {}
        self.player_entries = {}
        self.innings_list = []
        self.current_innings_index = 0
        self.match_saved = False
        self.result = None
        self._undo_snapshot = None
        self._styles()
        self.shell = ttk.Frame(self.root, style="App.TFrame")
        self.shell.pack(fill="both", expand=True)
        self.sidebar = ttk.Frame(self.shell, style="Sidebar.TFrame", width=225)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        self.main = ttk.Frame(self.shell, style="App.TFrame")
        self.main.pack(side="right", fill="both", expand=True)
        brand = ttk.Frame(self.sidebar, style="Sidebar.TFrame", padding=20)
        brand.pack(fill="x")
        ttk.Label(brand, text="CL", style="Brand.TLabel", font=(FONT, 27, "bold")).pack(anchor="w")
        ttk.Label(brand, text="CRICKET LEAGUE", style="Brand.TLabel").pack(anchor="w")
        ttk.Label(brand, text="SCOREKEEPER • V3", style="SideMuted.TLabel").pack(anchor="w", pady=(5,0))
        ttk.Separator(self.sidebar).pack(fill="x", padx=15, pady=15)
        for label, cmd in [("⌂  Dashboard", self.show_dashboard), ("＋  Start New Match", self.show_setup),
                           ("▤  Match History", self.show_history), ("▥  Analytics & Reports", self.show_analytics)]:
            ttk.Button(self.sidebar, text=label, style="Nav.TButton", command=cmd).pack(fill="x", padx=9, pady=4)
        ttk.Label(self.sidebar, text="OFFLINE • LOCAL DATA", style="SideMuted.TLabel").pack(side="bottom", anchor="w", padx=20, pady=18)
        self.header = ttk.Frame(self.main, style="App.TFrame", padding=(25,17))
        self.header.pack(fill="x")
        self.breadcrumb = ttk.Label(self.header, text="WORKSPACE / DASHBOARD", style="Muted.TLabel")
        self.breadcrumb.pack(anchor="w")
        self.heading = ttk.Label(self.header, text="Dashboard", style="Title.TLabel")
        self.heading.pack(anchor="w", pady=(5,0))
        ttk.Separator(self.main).pack(fill="x", padx=25)
        self.content = ttk.Frame(self.main, style="App.TFrame", padding=25)
        self.content.pack(fill="both", expand=True)
        self.show_dashboard()

    def _styles(self):
        s=ttk.Style(self.root); s.theme_use("clam")
        s.configure("App.TFrame",background=BG); s.configure("Sidebar.TFrame",background=SIDEBAR)
        s.configure("Panel.TFrame",background=PANEL); s.configure("PanelAlt.TFrame",background=PANEL_ALT)
        s.configure("TLabel",background=BG,foreground=WHITE,font=(FONT,10))
        s.configure("Muted.TLabel",background=BG,foreground=MUTED,font=(FONT,9))
        s.configure("Title.TLabel",background=BG,foreground=WHITE,font=(FONT,22,"bold"))
        s.configure("Panel.TLabel",background=PANEL,foreground=WHITE,font=(FONT,10))
        s.configure("PanelMuted.TLabel",background=PANEL,foreground=MUTED,font=(FONT,9))
        s.configure("CardTitle.TLabel",background=PANEL,foreground=GOLD,font=(FONT,9,"bold"))
        s.configure("Brand.TLabel",background=SIDEBAR,foreground=GOLD,font=(FONT,14,"bold"))
        s.configure("SideMuted.TLabel",background=SIDEBAR,foreground=MUTED,font=(FONT,8))
        s.configure("Nav.TButton",background=SIDEBAR,foreground=WHITE,borderwidth=0,padding=12,anchor="w")
        s.map("Nav.TButton",background=[("active",PANEL_ALT)])
        s.configure("Primary.TButton",background=GOLD,foreground=BG,padding=10,font=(FONT,10,"bold"))
        s.map("Primary.TButton",background=[("active",GOLD_HOVER)])
        s.configure("Secondary.TButton",background=PANEL_ALT,foreground=WHITE,padding=9)
        s.configure("Danger.TButton",background="#512832",foreground=WHITE,padding=9)
        s.configure("TEntry",fieldbackground="#101B2D",foreground=WHITE,insertcolor=WHITE,padding=7)
        s.configure("TCombobox",fieldbackground="#101B2D",background="#101B2D",foreground=WHITE,padding=7)
        s.map("TCombobox",fieldbackground=[("readonly","#101B2D")],foreground=[("readonly",WHITE)])
        s.configure("Treeview",background="#101B2D",fieldbackground="#101B2D",foreground=WHITE,rowheight=28)
        s.configure("Treeview.Heading",background=PANEL_ALT,foreground=GOLD,font=(FONT,9,"bold"))

    def _screen(self, title, crumb):
        for w in self.content.winfo_children(): w.destroy()
        self.heading.configure(text=title); self.breadcrumb.configure(text=crumb)
    def _panel(self,parent=None):
        return ttk.Frame(parent or self.content,style="Panel.TFrame",padding=16)
    def _field(self,parent,label,var,values=None,width=30):
        box=ttk.Frame(parent,style="Panel.TFrame"); box.pack(fill="x",pady=5)
        ttk.Label(box,text=label,style="CardTitle.TLabel").pack(anchor="w",pady=(0,4))
        if values is None: w=ttk.Entry(box,textvariable=var,width=width)
        else: w=ttk.Combobox(box,textvariable=var,values=values,state="readonly",width=width)
        w.pack(fill="x"); return w
    def _page_title(self,title,sub):
        ttk.Label(self.content,text=title,style="Title.TLabel").pack(anchor="w")
        ttk.Label(self.content,text=sub,style="Muted.TLabel").pack(anchor="w",pady=(4,16))

    def show_dashboard(self):
        self._screen("Dashboard","WORKSPACE / DASHBOARD")
        self._page_title("Cricket League Scorekeeper","Create a match, record every delivery and review saved match records.")
        records=self.repository.all()
        grid=ttk.Frame(self.content,style="App.TFrame"); grid.pack(fill="x")
        for label,value in [("SAVED MATCHES",str(len(records))),("ACTIVE SESSION","YES" if self.match and not self.match_saved else "NO"),("APPLICATION VERSION","V3")]:
            card=self._panel(grid); card.pack(side="left",fill="both",expand=True,padx=(0,12))
            ttk.Label(card,text=label,style="CardTitle.TLabel").pack(anchor="w")
            ttk.Label(card,text=value,style="Title.TLabel").pack(anchor="w",pady=8)
        p=self._panel(); p.pack(fill="x",pady=18)
        ttk.Label(p,text="MATCH CENTRE",style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(p,text="Setup → Register squads → Live scoring → Innings progression → Result → Save",
                  style="Panel.TLabel",font=(FONT,12,"bold")).pack(anchor="w",pady=10)
        ttk.Button(p,text="Start New Match",style="Primary.TButton",command=self.show_setup).pack(anchor="w")

    def show_setup(self):
        self._screen("Match Setup","MATCH CENTRE / NEW MATCH")
        self._page_title("Create a match","Set the teams, format, squad size and toss.")
        panel=self._panel(); panel.pack(fill="x")
        self.team_a=tk.StringVar(); self.team_b=tk.StringVar()
        self.format_var=tk.StringVar(value="T20 International"); self.overs_var=tk.StringVar(value="20")
        self.count_var=tk.StringVar(value="11"); self.toss_var=tk.StringVar(); self.decision_var=tk.StringVar(value="Bat")
        left=ttk.Frame(panel,style="Panel.TFrame"); left.pack(side="left",fill="both",expand=True,padx=(0,15))
        right=ttk.Frame(panel,style="Panel.TFrame"); right.pack(side="left",fill="both",expand=True)
        self._field(left,"TEAM A",self.team_a); self._field(left,"TEAM B",self.team_b)
        self._field(left,"MATCH FORMAT",self.format_var,("T20 International","ODI International","Test","Custom Overs"))
        self.overs_entry=self._field(right,"OVERS LIMIT (OPTIONAL FOR TEST)",self.overs_var)
        self._field(right,"PLAYERS PER TEAM",self.count_var,tuple(str(i) for i in range(2,16)))
        self.toss_box=self._field(right,"TOSS WINNER",self.toss_var,())
        self._field(right,"TOSS DECISION",self.decision_var,("Bat","Bowl"))
        def update(*_):
            teams=[x.strip() for x in (self.team_a.get(),self.team_b.get()) if x.strip()]
            self.toss_box.configure(values=teams)
            if self.toss_var.get() not in teams:self.toss_var.set("")
            fmt=self.format_var.get()
            if fmt=="Test":
                self.overs_var.set("")
            elif fmt=="T20 International":self.overs_var.set("20")
            elif fmt=="ODI International":self.overs_var.set("50")
            elif fmt=="Custom Overs":self.overs_var.set("")
        self.team_a.trace_add("write",update); self.team_b.trace_add("write",update); self.format_var.trace_add("write",update)
        self._field(right,"",tk.StringVar(value="Test format supports four innings; overs may be blank.")) if False else None
        ttk.Button(self.content,text="Continue to Player Registration  →",style="Primary.TButton",command=self._create_match).pack(anchor="e",pady=18)

    def _create_match(self):
        try:
            overs=int(self.overs_var.get()) if self.overs_var.get().strip() else None
            self.match=self.setup_service.create_match(self.team_a.get(),self.team_b.get(),self.format_var.get(),overs)
            if self.toss_var.get() not in (self.match.team_a,self.match.team_b):raise ValueError("Select a valid toss winner.")
            if self.decision_var.get() not in ("Bat","Bowl"):raise ValueError("Select toss decision.")
            self.match.set_toss(self.toss_var.get(),self.decision_var.get())
            self.player_count=int(self.count_var.get())
        except (ValueError,TypeError) as e:
            messagebox.showerror("Match setup",str(e),parent=self.root);return
        self.match_setup={"overs":overs,"format":self.match.match_format}
        self.show_registration()

    def show_registration(self):
        self._screen("Player Registration","MATCH CENTRE / PLAYER REGISTRATION")
        self._page_title("Register playing squads",f"Enter {self.player_count} players for each team. Names must be unique.")
        canvas=tk.Canvas(self.content,bg=BG,highlightthickness=0); sb=ttk.Scrollbar(self.content,orient="vertical",command=canvas.yview)
        inner=ttk.Frame(canvas,style="App.TFrame"); inner.bind("<Configure>",lambda e:canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0,0),window=inner,anchor="nw");canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left",fill="both",expand=True);sb.pack(side="right",fill="y")
        self.player_entries={}
        for team in (self.match.team_a,self.match.team_b):
            panel=self._panel(inner);panel.pack(fill="x",pady=(0,12))
            ttk.Label(panel,text=team.upper(),style="CardTitle.TLabel").pack(anchor="w")
            entries=[]
            for n in range(self.player_count):
                row=ttk.Frame(panel,style="Panel.TFrame");row.pack(fill="x",pady=3)
                ttk.Label(row,text=f"PLAYER {n+1:02d}",style="PanelMuted.TLabel",width=12).pack(side="left")
                name=ttk.Entry(row);name.insert(0,f"{team} Player {n+1}");name.pack(side="left",fill="x",expand=True,padx=8)
                role=tk.StringVar(value="Batter")
                ttk.Combobox(row,textvariable=role,values=self.player_service.VALID_ROLES,state="readonly",width=16).pack(side="right")
                entries.append((name,role))
            self.player_entries[team]=entries
        ttk.Button(inner,text="Start First Innings  →",style="Primary.TButton",command=self._start_match).pack(anchor="e",pady=12)

    def _start_match(self):
        try:
            for team,entries in self.player_entries.items():
                for name,role in entries:self.player_service.register_player(self.match,name.get(),role.get(),team)
            a,b=self.match.team_a,self.match.team_b
            first=self.match.toss_winner if self.match.toss_decision=="Bat" else (b if self.match.toss_winner==a else a)
            self.innings_order=[(first,b if first==a else a)] if self.match.match_format!="Test" else [(first,b if first==a else a),(b if first==a else a,first),(first,b if first==a else a),(b if first==a else a,first)]
            if self.match.match_format!="Test": self.innings_order.append((b if first==a else a,first))
            self.innings_list=[];self.current_innings_index=0;self.match_saved=False;self.result=None;self._undo_snapshot=None
            self._begin_innings()
        except ValueError as e:messagebox.showerror("Player registration",str(e),parent=self.root)

    def _begin_innings(self):
        self._undo_snapshot=None
        batting,bowling=self.innings_order[self.current_innings_index]
        batters=[p.name for p in self.match.players[batting]]
        bowlers=[p.name for p in self.match.players[bowling]]
        self.current_innings=Innings(batting,bowling,batters[0],batters[1],batters)
        self.current_innings.current_bowler=bowlers[0]
        self.innings_list.append(self.current_innings)
        self.show_scoring()

    def show_scoring(self):
        inn=self.current_innings
        self._screen("Live Scoring",f"MATCH CENTRE / INNINGS {self.current_innings_index+1}")
        self._page_title(f"{inn.batting_team} batting",f"Innings {self.current_innings_index+1} of {len(self.innings_order)} • Bowling: {inn.bowling_team}")
        top=self._panel();top.pack(fill="x",pady=(0,12))
        self.score_label=ttk.Label(top,text="",style="Title.TLabel");self.score_label.pack(anchor="w")
        self.overs_label=ttk.Label(top,text="",style="PanelMuted.TLabel");self.overs_label.pack(anchor="w",pady=5)
        # Keep the action row before the expanding content frame. With pack(),
        # an expanding body packed first can consume the available height and
        # push the action buttons outside the visible window.
        controls=self._button_row(self.content)
        ttk.Button(controls,text="Record Delivery",style="Primary.TButton",
                   command=self._record_delivery).pack(side="left",padx=(0,8),pady=4)
        ttk.Button(controls,text="Undo Last Delivery",style="Secondary.TButton",
                   command=self._undo_delivery,width=24).pack(side="left",padx=(0,8),pady=4)
        ttk.Button(controls,text="Complete / Next Innings  →",style="Primary.TButton",
                   command=self._next_innings,width=30).pack(side="right",padx=(8,0),pady=4)

        body=ttk.Frame(self.content,style="App.TFrame");body.pack(fill="both",expand=True)
        left=self._panel(body)
        left.pack(side="left",fill="y",expand=False,padx=(0,10),anchor="n")
        right=self._panel(body);right.pack(side="left",fill="both",expand=True)
        ttk.Label(left,text="RECORD DELIVERY",style="CardTitle.TLabel").pack(anchor="w",pady=(0,8))
        self.striker_var=tk.StringVar(value=inn.striker);self.non_var=tk.StringVar(value=inn.non_striker)
        self.bowler_var=tk.StringVar(value=inn.current_bowler)
        self._field(left,"STRIKER",self.striker_var,tuple(p.name for p in self.match.players[inn.batting_team]))
        self._field(left,"NON-STRIKER",self.non_var,tuple(p.name for p in self.match.players[inn.batting_team]))
        self._field(left,"BOWLER",self.bowler_var,tuple(p.name for p in self.match.players[inn.bowling_team]))
        self.runs_var=tk.StringVar(value="0");self.extra_type_var=tk.StringVar(value="None");self.extras_var=tk.StringVar(value="0")
        self._field(left,"RUNS OFF BAT",self.runs_var,tuple(str(i) for i in range(0,7)))
        self._field(left,"EXTRA TYPE",self.extra_type_var,("None","Wide","No-ball","Bye","Leg-bye"))
        self._field(left,"TOTAL EXTRAS (INCLUDES PENALTY)",self.extras_var)
        self.wicket_var=tk.BooleanVar(value=False);ttk.Checkbutton(left,text="Wicket on delivery",variable=self.wicket_var).pack(anchor="w",pady=5)
        self.wicket_type_var=tk.StringVar(value="Bowled")
        self.dismissed_var=tk.StringVar(value=inn.striker)
        self._field(left,"DISMISSAL",self.wicket_type_var,("Bowled","Caught","LBW","Run out","Stumped","Hit wicket"))
        self._field(left,"DISMISSED BATTER",self.dismissed_var,(inn.striker,inn.non_striker))
        ttk.Label(right,text="CURRENT INNINGS",style="CardTitle.TLabel").pack(anchor="w")
        self.score_tree=ttk.Treeview(right,columns=("ball","batter","runs","extra","wicket"),show="headings",height=11)
        for c,t,w in [("ball","BALL",55),("batter","BATTER",150),("runs","BAT",45),("extra","EXTRAS",65),("wicket","WICKET",110)]:
            self.score_tree.heading(c,text=t);self.score_tree.column(c,width=w,anchor="center")
        self.score_tree.pack(fill="both",expand=True,pady=8)
        self._refresh_score()

    def _button_row(self,parent):
        row=ttk.Frame(parent,style="App.TFrame");row.pack(fill="x",pady=10);return row

    def _record_delivery(self):
        inn=self.current_innings
        try:
            if self.striker_var.get()!=inn.striker or self.non_var.get()!=inn.non_striker:
                raise ValueError("Use the current striker and non-striker shown by the scorekeeper.")
            if self.striker_var.get()==self.non_var.get():raise ValueError("Striker and non-striker must be different.")
            if self.bowler_var.get() not in [p.name for p in self.match.players[inn.bowling_team]]:raise ValueError("Select a registered bowler.")
            runs=int(self.runs_var.get()); extras=int(self.extras_var.get())
            et=None if self.extra_type_var.get()=="None" else self.extra_type_var.get()
            if et is None:extras=0
            if et in ("Bye","Leg-bye","Wide"):runs=0
            dismissed=self.dismissed_var.get()
            if self.wicket_var.get() and dismissed not in (inn.striker,inn.non_striker):raise ValueError("Select a batter currently at the crease.")
            delivery=Delivery(inn.striker,self.bowler_var.get(),runs,extras,et,self.wicket_var.get(),
                              self.wicket_type_var.get() if self.wicket_var.get() else None,
                              dismissed if self.wicket_var.get() else None)
            self._undo_snapshot=copy.deepcopy(inn)
            self.scoring_service.process_delivery(inn,delivery)
            target=self._target_for_current_innings()
            if target is not None and inn.total_runs >= target:
                inn.is_completed=True
            if self.result_service.check_innings_completion(inn,self.match.overs):
                messagebox.showinfo("Innings complete","Innings completed. Select Complete / Next Innings to continue.",parent=self.root)
            self.wicket_var.set(False);self.runs_var.set("0");self.extra_type_var.set("None");self.extras_var.set("0")
            self.show_scoring()
        except (ValueError,TypeError) as e:messagebox.showerror("Invalid delivery",str(e),parent=self.root)

    def _target_for_current_innings(self):
        if self.match.match_format == "Test" and self.current_innings_index == 3:
            first, second, third = self.innings_list[:3]
            return max(1, first.total_runs + third.total_runs - second.total_runs + 1)
        if self.match.match_format != "Test" and self.current_innings_index == 1:
            return self.innings_list[0].total_runs + 1
        return None

    def _refresh_score(self):
        inn=self.current_innings
        self.score_label.configure(text=f"{inn.total_runs}/{inn.wickets}")
        rr_text = f"{inn.total_runs / (inn.legal_balls / 6):.2f}" if inn.legal_balls else "—"
        target=self._target_for_current_innings()
        target_text=f"    Target {target}" if target is not None else ""
        self.overs_label.configure(text=f"Overs {inn.get_overs()}    Run rate {rr_text}{target_text}    Striker: {inn.striker}    Non-striker: {inn.non_striker}")
        for x in self.score_tree.get_children():self.score_tree.delete(x)
        legal_count=0
        for d in inn.deliveries:
            if d.is_legal:
                legal_count += 1
                ball=f"{(legal_count-1)//6}.{(legal_count-1)%6+1}"
            else:
                ball=f"{legal_count//6}.{legal_count%6+1}*"
            self.score_tree.insert("","end",values=(ball,d.batsman,d.runs,d.extras,d.wicket_type or "—"))

    def _undo_delivery(self):
        if self._undo_snapshot is None:
            messagebox.showinfo("Undo","There is no delivery to undo.",parent=self.root); return
        self.current_innings=copy.deepcopy(self._undo_snapshot)
        self.innings_list[-1]=self.current_innings
        self._undo_snapshot=None
        self.show_scoring()

    def _next_innings(self):
        if not self.current_innings.is_completed:
            if not messagebox.askyesno("End innings early","This innings has not reached all-out or its overs limit. End it manually?",parent=self.root):return
            self.current_innings.is_completed=True
        if self.current_innings_index+1 < len(self.innings_order):
            self.current_innings_index+=1;self._begin_innings()
        else:
            self._finish_match()

    def _finish_match(self):
        try:
            if self.match.match_format=="Test":
                self.result=self.result_service.calculate_test_result(self.innings_list,self.match.team_a,self.match.team_b)
            else:
                self.result=self.result_service.calculate_limited_overs_result(*self.innings_list)
            self._save_match()
            self.show_result()
        except ValueError as e:messagebox.showerror("Match result",str(e),parent=self.root)

    def _save_match(self):
        if self.match_saved:return
        record={"format":self.match.match_format,"overs_limit":self.match.overs,
                "team_a":self.match.team_a,"team_b":self.match.team_b,
                "toss_winner":self.match.toss_winner,"toss_decision":self.match.toss_decision,
                "players":{t:[p.get_details() for p in ps] for t,ps in self.match.players.items()},
                "innings":[i.get_innings_details() for i in self.innings_list],"result":self.result,
                "status":"Completed"}
        self.repository.save(record);self.match_saved=True

    def show_result(self):
        self._screen("Match Result","MATCH CENTRE / RESULT")
        self._page_title("Match completed","The final scorecard has been saved locally.")
        panel=self._panel();panel.pack(fill="x")
        ttk.Label(panel,text=self.result["result"],style="Title.TLabel",wraplength=800).pack(anchor="w",pady=10)
        for n,inn in enumerate(self.innings_list,1):
            ttk.Label(panel,text=f"Innings {n}: {inn.batting_team} — {inn.total_runs}/{inn.wickets} ({inn.get_overs()} overs)",style="Panel.TLabel").pack(anchor="w",pady=3)
        ttk.Button(self.content,text="Return to Dashboard",style="Primary.TButton",command=self.show_dashboard).pack(anchor="e",pady=15)

    def show_history(self):
        self._screen("Match History", "WORKSPACE / SAVED MATCHES")
        self._page_title("Match archive", "Search, review, edit or delete completed match records.")
        panel = self._panel()
        panel.pack(fill="both", expand=True)
        self.history_search = tk.StringVar()
        search_row = ttk.Frame(panel, style="Panel.TFrame")
        search_row.pack(fill="x", pady=(0, 8))
        ttk.Label(search_row, text="SEARCH MATCH ID / TEAM", style="CardTitle.TLabel").pack(side="left", padx=(0, 8))
        ttk.Entry(search_row, textvariable=self.history_search, width=35).pack(side="left", padx=(0, 8))
        ttk.Button(search_row, text="Search", style="Secondary.TButton", command=self._refresh_history).pack(side="left")
        self.history_tree = ttk.Treeview(panel, columns=("id", "teams", "format", "date", "result"), show="headings", height=15)
        for c, t, w in (("id", "ID", 90), ("teams", "TEAMS", 250), ("format", "FORMAT", 130), ("date", "DATE", 160), ("result", "RESULT", 360)):
            self.history_tree.heading(c, text=t)
            self.history_tree.column(c, width=w)
        self.history_tree.pack(fill="both", expand=True)
        self.history_tree.bind("<Double-1>", lambda _event: self._view_history_record(self.history_tree))
        controls = ttk.Frame(self.content, style="App.TFrame")
        controls.pack(fill="x", pady=10)
        ttk.Button(controls, text="View Details", style="Primary.TButton", command=lambda: self._view_history_record(self.history_tree)).pack(side="left", padx=(0, 8))
        ttk.Button(controls, text="Edit Match Labels", style="Secondary.TButton", command=self._edit_history_record).pack(side="left", padx=(0, 8))
        ttk.Button(controls, text="Delete Match", style="Danger.TButton", command=self._delete_history_record).pack(side="left")
        ttk.Button(controls, text="Refresh", style="Secondary.TButton", command=self._refresh_history).pack(side="right")
        self._refresh_history()

    def _refresh_history(self):
        if not hasattr(self, "history_tree"):
            return
        term = self.history_search.get().strip().lower()
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        for record in reversed(self.repository.all()):
            searchable = f"{record.get('match_id', '')} {record.get('team_a', '')} {record.get('team_b', '')}".lower()
            if term and term not in searchable:
                continue
            result = (record.get("result") or {}).get("result", "")
            self.history_tree.insert("", "end", iid=record.get("match_id"), values=(
                record.get("match_id", ""), f"{record.get('team_a', '')} vs {record.get('team_b', '')}",
                record.get("format", ""), record.get("created_at", ""), result))

    def _selected_history_record(self):
        selected = self.history_tree.selection()
        if not selected:
            messagebox.showinfo("Match record", "Select a saved match first.", parent=self.root)
            return None
        match_id = selected[0]
        return next((r for r in self.repository.all() if r.get("match_id") == match_id), None)

    def _edit_history_record(self):
        record = self._selected_history_record()
        if not record:
            return
        win = tk.Toplevel(self.root)
        win.title("Edit match labels")
        win.geometry("420x280")
        win.configure(bg=BG)
        team_a = tk.StringVar(value=record.get("team_a", ""))
        team_b = tk.StringVar(value=record.get("team_b", ""))
        match_format = tk.StringVar(value=record.get("format", ""))
        panel = self._panel(win)
        panel.pack(fill="both", expand=True, padx=16, pady=16)
        self._field(panel, "TEAM A", team_a)
        self._field(panel, "TEAM B", team_b)
        self._field(panel, "FORMAT", match_format, ("T20 International", "ODI International", "Test", "Custom Overs"))
        def save_changes():
            a, b = team_a.get().strip(), team_b.get().strip()
            if not a or not b or a.casefold() == b.casefold():
                messagebox.showerror("Invalid teams", "Enter two different non-blank team names.", parent=win)
                return
            old_a, old_b = record.get("team_a", ""), record.get("team_b", "")
            innings = record.get("innings", [])
            for item in innings:
                if item.get("batting_team") == old_a:
                    item["batting_team"] = a
                elif item.get("batting_team") == old_b:
                    item["batting_team"] = b
                if item.get("bowling_team") == old_a:
                    item["bowling_team"] = a
                elif item.get("bowling_team") == old_b:
                    item["bowling_team"] = b
            players = record.get("players", {})
            if old_a in players:
                players[a] = players.pop(old_a)
            if old_b in players:
                players[b] = players.pop(old_b)
            result = record.get("result") or {}
            if result.get("winner") == old_a:
                result["winner"] = a
            elif result.get("winner") == old_b:
                result["winner"] = b
            if result.get("result"):
                result["result"] = result["result"].replace(old_a, a).replace(old_b, b)
            toss_winner = record.get("toss_winner")
            if toss_winner == old_a:
                toss_winner = a
            elif toss_winner == old_b:
                toss_winner = b
            self.repository.update(record["match_id"], {
                "team_a": a, "team_b": b, "format": match_format.get(),
                "innings": innings, "players": players, "result": result,
                "toss_winner": toss_winner
            })
            win.destroy()
            self._refresh_history()
        ttk.Button(panel, text="Save Changes", style="Primary.TButton", command=save_changes).pack(anchor="e", pady=10)

    def _delete_history_record(self):
        record = self._selected_history_record()
        if not record:
            return
        if not messagebox.askyesno("Confirm deletion", f"Permanently delete match {record.get('match_id')}?", parent=self.root):
            return
        self.repository.delete(record["match_id"])
        self._refresh_history()

    def _view_history_record(self, tree):
        selected=tree.selection()
        if not selected:
            messagebox.showinfo("Match details","Select a saved match first.",parent=self.root);return
        match_id=selected[0]
        record=next((r for r in self.repository.all() if r.get("match_id")==match_id),None)
        if not record:return
        win=tk.Toplevel(self.root);win.title(f"Match {match_id}");win.geometry("760x620");win.configure(bg=BG)
        ttk.Label(win,text=f"{record.get('team_a')} vs {record.get('team_b')}",style="Title.TLabel").pack(anchor="w",padx=18,pady=(18,6))
        ttk.Label(win,text=(record.get("result") or {}).get("result","Result unavailable"),style="Muted.TLabel").pack(anchor="w",padx=18)
        box=tk.Text(win,bg="#101B2D",fg=WHITE,insertbackground=WHITE,wrap="word",font=(FONT,10),relief="flat")
        box.pack(fill="both",expand=True,padx=18,pady=18)
        for no,inn in enumerate(record.get("innings",[]),1):
            box.insert("end",f"INNINGS {no} — {inn.get('batting_team')}\n")
            box.insert("end",f"Score: {inn.get('total_runs')}/{inn.get('wickets')} | Overs: {inn.get('overs')}\n")
            for d in inn.get("deliveries",[]):
                extras=f" + {d.get('extras')} {d.get('extra_type')}" if d.get("extra_type") else ""
                wicket=f" | WICKET: {d.get('wicket_type')} ({d.get('dismissed_batsman')})" if d.get("wicket") else ""
                box.insert("end",f"  {d.get('batsman')} vs {d.get('bowler')}: {d.get('runs')} runs{extras}{wicket}\n")
            box.insert("end","\n")
        box.configure(state="disabled")

    def show_analytics(self):
        self._screen("Analytics & Reports", "INSIGHTS / ANALYTICS")
        self._page_title("Performance analysis", "Filter saved innings, review grouped statistics and inspect cumulative scoring.")
        records = self.repository.all()
        filter_panel = self._panel()
        filter_panel.pack(fill="x", pady=(0, 10))
        self.analytics_search = tk.StringVar()
        self.analytics_format = tk.StringVar(value="All")
        self.analytics_match = tk.StringVar(value="All matches")
        self.analytics_innings = tk.StringVar(value="Innings 1")
        row = ttk.Frame(filter_panel, style="Panel.TFrame")
        row.pack(fill="x")
        ttk.Label(row, text="SEARCH TEAM / MATCH ID", style="CardTitle.TLabel").pack(side="left", padx=(0, 8))
        search = ttk.Entry(row, textvariable=self.analytics_search, width=22)
        search.pack(side="left", padx=(0, 12))
        ttk.Label(row, text="FORMAT", style="CardTitle.TLabel").pack(side="left", padx=(0, 8))
        ttk.Combobox(row, textvariable=self.analytics_format,
                     values=("All", "T20 International", "ODI International", "Test", "Custom Overs"),
                     state="readonly", width=19).pack(side="left", padx=(0, 12))
        ttk.Label(row, text="MATCH CHART", style="CardTitle.TLabel").pack(side="left", padx=(0, 8))
        match_options = ["All matches"] + [f'{r.get("match_id")} | {r.get("team_a")} vs {r.get("team_b")}' for r in records]
        ttk.Combobox(row, textvariable=self.analytics_match, values=match_options,
                     state="readonly", width=30).pack(side="left", padx=(0, 10))
        ttk.Label(row, text="INNINGS", style="CardTitle.TLabel").pack(side="left", padx=(0, 8))
        ttk.Combobox(row, textvariable=self.analytics_innings,
                     values=("Innings 1", "Innings 2", "Innings 3", "Innings 4"),
                     state="readonly", width=10).pack(side="left", padx=(0, 10))
        ttk.Button(row, text="Apply Filters", style="Primary.TButton", command=self._refresh_analytics).pack(side="left")

        self.analytics_summary = self._panel()
        self.analytics_summary.pack(fill="x", pady=(0, 10))
        self.analytics_summary_labels = []
        for label in ("INNINGS", "AVERAGE RUNS", "MEDIAN RUNS", "90TH PERCENTILE"):
            item = ttk.Label(self.analytics_summary, text=f"{label}: —", style="Panel.TLabel", font=(FONT, 11, "bold"))
            item.pack(side="left", padx=(0, 24), pady=4)
            self.analytics_summary_labels.append(item)

        body = ttk.Frame(self.content, style="App.TFrame")
        body.pack(fill="both", expand=True)
        left = self._panel(body)
        left.pack(side="left", fill="both", expand=True, padx=(0, 10))
        right = self._panel(body)
        right.pack(side="left", fill="both", expand=True)
        ttk.Label(left, text="FILTERED INNINGS", style="CardTitle.TLabel").pack(anchor="w")
        self.analytics_tree = ttk.Treeview(left, columns=("match", "format", "innings", "team", "score"), show="headings", height=9)
        for col, title, width in (("match", "MATCH ID", 85), ("format", "FORMAT", 120), ("innings", "INN", 45), ("team", "BATTING TEAM", 145), ("score", "RUNS/WKTS", 90)):
            self.analytics_tree.heading(col, text=title)
            self.analytics_tree.column(col, width=width, anchor="center")
        self.analytics_tree.pack(fill="both", expand=True, pady=8)
        ttk.Label(left, text="PANDAS GROUPING BY FORMAT", style="CardTitle.TLabel").pack(anchor="w", pady=(8, 3))
        self.analytics_group_label = ttk.Label(left, text="No saved innings", style="PanelMuted.TLabel")
        self.analytics_group_label.pack(anchor="w")
        ttk.Button(left, text="Export Filtered CSV", style="Primary.TButton", command=self._export_csv).pack(anchor="e", pady=10)
        ttk.Label(right, text="CUMULATIVE RUNS BY OVER", style="CardTitle.TLabel").pack(anchor="w")
        self.chart_host = ttk.Frame(right, style="Panel.TFrame")
        self.chart_host.pack(fill="both", expand=True, pady=8)
        self._refresh_analytics()

    def _refresh_analytics(self):
        records = self.repository.all()
        frame, grouped, summary = analyse_innings(records, self.analytics_search.get(), self.analytics_format.get())
        self.analytics_frame = frame
        values = (f"INNINGS: {summary['innings_count']}", f"AVERAGE RUNS: {summary['average_runs']:.1f}",
                  f"MEDIAN RUNS: {summary['median_runs']:.1f}", f"90TH PERCENTILE: {summary['percentile_90']:.1f}")
        for label, value in zip(self.analytics_summary_labels, values):
            label.configure(text=value)
        for item in self.analytics_tree.get_children():
            self.analytics_tree.delete(item)
        for _, row in frame.iterrows():
            self.analytics_tree.insert("", "end", values=(row["match_id"], row["format"], row["innings_no"],
                                      row["batting_team"], f"{row['runs']}/{row['wickets']}"))
        if grouped.empty:
            self.analytics_group_label.configure(text="No data for the selected filters.")
        else:
            details = [f"{r['format']}: {int(r['match_innings'])} innings, avg {r['average_runs']:.1f}, total {int(r['total_runs'])} runs"
                       for _, r in grouped.iterrows()]
            self.analytics_group_label.configure(text="\n".join(details))
        for child in self.chart_host.winfo_children():
            child.destroy()
        selected = self.analytics_match.get()
        selected_id = selected.split(" | ", 1)[0] if selected != "All matches" else None
        selected_record = next((r for r in records if r.get("match_id") == selected_id), None) if selected_id else None
        if selected_record is None and not frame.empty:
            selected_id = str(frame.iloc[0]["match_id"])
            selected_record = next((r for r in records if r.get("match_id") == selected_id), None)
        innings_data = []
        if selected_record:
            for number, innings in enumerate(selected_record.get("innings", []), start=1):
                if self.analytics_format.get() not in ("All", selected_record.get("format")):
                    continue
                if self.analytics_search.get().strip() and not any(self.analytics_search.get().lower() in str(selected_record.get(k, "")).lower()
                        for k in ("team_a", "team_b", "match_id")):
                    continue
                innings_data.append((number, innings))
        if innings_data:
            requested_number = int(self.analytics_innings.get().split()[-1])
            selected_innings = next((item for item in innings_data if item[0] == requested_number), innings_data[0])
            number, innings = selected_innings
            figure = cumulative_runs_figure(innings, f"{innings.get('batting_team', 'Team')} — Innings {number}")
        else:
            figure = cumulative_runs_figure({}, "Cumulative Runs by Over")
        from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
        canvas = FigureCanvasTkAgg(figure, master=self.chart_host)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def _export_csv(self):
        if not hasattr(self, "analytics_frame"):
            records = self.repository.all()
            frame, _, _ = analyse_innings(records)
        else:
            frame = self.analytics_frame
        path = filedialog.asksaveasfilename(parent=self.root, defaultextension=".csv",
                    filetypes=[("CSV files", "*.csv")], initialfile="cricket_filtered_report.csv")
        if not path:
            return
        frame.to_csv(path, index=False, encoding="utf-8-sig")
        messagebox.showinfo("Export complete", f"Filtered report exported to:\n{path}", parent=self.root)

    def confirm_exit(self):
        if messagebox.askyesno("Exit","Close Cricket League Scorekeeper?",parent=self.root):self.root.destroy()
    def run(self):self.root.mainloop()


if __name__=="__main__":ScoreKeeperApp().run()