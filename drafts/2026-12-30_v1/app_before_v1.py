import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
from datetime import datetime
import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from src.services import match_service, scoring_service
from src.storage import csv_repository as repo
from src.analytics.analysis import match_summary, filter_matches
from src.reports.chart_generator import create_innings_chart
from src.configs.paths import DATA_DIR
from src.configs.const import BG,GOLD,PANEL,WHITE

class ScoreKeeperApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Cricket League Scorekeeper")
        self.root.geometry("1180x780")
        self.root.minsize(960, 650)
        self.root.configure(bg=BG)
        self.container = tk.Frame(self.root, bg=BG)
        self.container.pack(fill="both", expand=True)
        self.current_match = None
        self.current_innings = 1
        self.show_home()

    def clear(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def heading(self, title, subtitle=""):
        tk.Label(self.container, text=title, font=("Arial", 24, "bold"),
                 fg=WHITE, bg=BG).pack(pady=(22, 4))
        if subtitle:
            tk.Label(self.container, text=subtitle, font=("Arial", 10),
                     fg="#AAB7CC", bg=BG).pack(pady=(0, 12))

    def button(self, parent, text, command, primary=False):
        return tk.Button(parent, text=text, command=command,
                         font=("Arial", 11, "bold"), padx=14, pady=7,
                         bg=GOLD if primary else PANEL,
                         fg=BG if primary else WHITE,
                         activebackground="#FFD34D", relief="flat", cursor="hand2")

    def show_home(self):
        self.clear()
        self.heading("CRICKET LEAGUE SCOREKEEPER", "A simple offline match scoring and analysis application")
        area = tk.Frame(self.container, bg=BG)
        area.pack(pady=28)
        for label, action in [
            ("New Match", self.show_new_match),
            ("Match History", self.show_history),
            ("Analytics & Reports", self.show_analytics),
            ("Exit", self.root.destroy)
        ]:
            self.button(area, label, action, label == "New Match").pack(fill="x", pady=9)

    def show_new_match(self):
        self.clear()
        self.heading("CREATE NEW MATCH", "Enter match details. Test overs are optional.")
        form = tk.Frame(self.container, bg=BG)
        form.pack()
        self.host = self.entry_row(form, "Host Team")
        self.visitor = self.entry_row(form, "Visitor Team")
        tk.Label(form, text="Match Format", fg=WHITE, bg=BG).pack(pady=(8, 2))
        self.format_var = tk.StringVar(value="T20 International")
        formats = ttk.Combobox(form, textvariable=self.format_var, state="readonly", width=34,
                               values=["T20 International", "ODI International", "Test", "Custom Overs"])
        formats.pack()
        self.overs = self.entry_row(form, "Overs (optional only for Test)")
        tk.Label(form, text="Players per team (2–15; default 11)", fg=WHITE, bg=BG).pack(pady=(8, 2))
        self.player_count_var = tk.StringVar(value="11")
        ttk.Spinbox(form, from_=2, to=15, textvariable=self.player_count_var, width=8).pack()
        tk.Label(form, text="Toss Winner", fg=WHITE, bg=BG).pack(pady=(8, 2))
        self.toss_var = tk.StringVar()
        self.toss = ttk.Combobox(form, textvariable=self.toss_var, state="readonly", width=34)
        self.toss.pack()
        self.host.bind("<KeyRelease>", self.update_toss)
        self.visitor.bind("<KeyRelease>", self.update_toss)
        tk.Label(form, text="Toss Decision", fg=WHITE, bg=BG).pack(pady=(8, 2))
        self.decision_var = tk.StringVar(value="Bat")
        ttk.Combobox(form, textvariable=self.decision_var, state="readonly", width=34,
                     values=["Bat", "Bowl"]).pack()
        actions = tk.Frame(self.container, bg=BG)
        actions.pack(pady=18)
        self.button(actions, "Back", self.show_home).pack(side="left", padx=6)
        self.button(actions, "Continue to Players", self.create_match, True).pack(side="left", padx=6)

    def entry_row(self, parent, label):
        tk.Label(parent, text=label, fg=WHITE, bg=BG).pack(pady=(8, 2))
        entry = tk.Entry(parent, font=("Arial", 11), width=37)
        entry.pack()
        return entry

    def update_toss(self, event=None):
        teams = [x for x in [self.host.get().strip(), self.visitor.get().strip()] if x]
        self.toss["values"] = teams
        if self.toss_var.get() not in teams:
            self.toss_var.set("")

    def create_match(self):
        try:
            setup = match_service.validate_setup(
                self.host.get(), self.visitor.get(), self.format_var.get(),
                self.overs.get(), self.toss_var.get(), self.decision_var.get()
            )
            match_service.create_match(setup)
            self.current_match = setup.match_id
            self.setup_data = setup
            self.player_count = int(self.player_count_var.get())
            self.show_players()
        except ValueError as error:
            messagebox.showerror("Check match details", str(error), parent=self.root)

    def show_players(self):
        self.clear()
        self.heading("PLAYER REGISTRATION", "Enter players for both teams (at least two each)")
        self.player_entries = {}
        for team in (self.setup_data.host_team, self.setup_data.visitor_team):
            tk.Label(self.container, text=team, font=("Arial", 14, "bold"),
                     fg=GOLD, bg=BG).pack(pady=(8, 2))
            box = tk.Frame(self.container, bg=BG)
            box.pack()
            entries = []
            for number in range(1, self.player_count + 1):
                entry = tk.Entry(box, width=28)
                entry.grid(row=(number-1)//2, column=(number-1)%2, padx=5, pady=3)
                entry.insert(0, f"{team} Player {number}")
                entries.append(entry)
            self.player_entries[team] = entries
        actions = tk.Frame(self.container, bg=BG)
        actions.pack(pady=15)
        self.button(actions, "Back", self.show_new_match).pack(side="left", padx=6)
        self.button(actions, "Start Scoring", self.start_scoring, True).pack(side="left", padx=6)

    def start_scoring(self):
        try:
            team_names = {
                team: [entry.get() for entry in entries]
                for team, entries in self.player_entries.items()
            }
            match_service.register_both_teams(self.current_match, team_names)
            self.current_innings = 1
            self.show_live()
        except ValueError as error:
            messagebox.showerror("Player registration", str(error), parent=self.root)

    def get_innings_target(self):
        """Return target and balls remaining when this innings is a chase."""
        if self.current_innings < 2:
            return None

        match = self.setup_data
        all_deliveries = repo.deliveries()
        if all_deliveries.empty:
            return None

        previous = all_deliveries[
            (all_deliveries.match_id == self.current_match)
            & (all_deliveries.innings_no < self.current_innings)
        ]

        if previous.empty:
            return None

        # For limited-overs matches, innings 2 chases innings 1.
        if match.innings_per_team == 1 and self.current_innings == 2:
            first_score = previous[previous.innings_no == 1]
            if first_score.empty:
                return None
            target = int(first_score.runs.fillna(0).sum() + first_score.extras.fillna(0).sum()) + 1
            return target

        # In a Test match, show a target only when the current side
        # has already completed its first innings and is batting again.
        if match.innings_per_team == 2 and self.current_innings == 4:
            current_batting_team = self.batting_team
            own_previous = previous[previous.batting_team == current_batting_team]
            opponent_previous = previous[previous.batting_team != current_batting_team]
            own_score = int(own_previous.runs.fillna(0).sum() + own_previous.extras.fillna(0).sum())
            opponent_score = int(opponent_previous.runs.fillna(0).sum() + opponent_previous.extras.fillna(0).sum())
            if opponent_previous.empty:
                return None
            return opponent_score - own_score + 1

        return None

    def show_live(self):
        self.clear()
        match = self.setup_data

        if self.current_innings <= match.innings_per_team * 2:
            first = match.first_batting_team
            batting = first if self.current_innings % 2 == 1 else (
                match.visitor_team if first == match.host_team else match.host_team)
        else:
            messagebox.showinfo("Match", "All scheduled innings have been completed.")
            self.show_home()
            return

        self.batting_team = batting
        self.heading(
            f"{match.host_team} vs {match.visitor_team}",
            f"Innings {self.current_innings} • Batting: {batting} • {match.match_format}"
        )

        summary = scoring_service.innings_summary(self.current_match, self.current_innings)
        self.score_label = tk.Label(
            self.container,
            text=f'{summary["runs"]}/{summary["wickets"]}    Overs {summary["overs"]}    Run rate {summary["run_rate"] if summary["run_rate"] is not None else "—"}',
            font=("Arial", 22, "bold"), fg=GOLD, bg=BG
        )
        self.score_label.pack(pady=8)

        self.target_label = tk.Label(
            self.container, text="", font=("Arial", 12, "bold"),
            fg="#8ED6FF", bg=BG
        )
        self.target_label.pack(pady=3)

        players = repo.players()
        names = players[
            (players.match_id == self.current_match) & (players.team == batting)
        ].player_name.tolist()

        if not names:
            names = ["Batter 1", "Batter 2"]
        while len(names) < 2:
            names.append(f"Batter {len(names) + 1}")

        bowl_team = match.visitor_team if batting == match.host_team else match.host_team
        bowlers = players[
            (players.match_id == self.current_match) & (players.team == bowl_team)
        ].player_name.tolist()

        # Restore the pair selected for this innings after a screen refresh.
        if not hasattr(self, "striker_name") or self.striker_name not in names:
            self.striker_name = names[0]
        if not hasattr(self, "non_striker_name") or self.non_striker_name not in names or self.non_striker_name == self.striker_name:
            self.non_striker_name = names[1]

        batter_box = tk.Frame(self.container, bg=BG)
        batter_box.pack(pady=5)

        tk.Label(batter_box, text="Striker", fg=WHITE, bg=BG).grid(row=0, column=0, padx=8)
        tk.Label(batter_box, text="Non-striker", fg=WHITE, bg=BG).grid(row=0, column=1, padx=8)

        self.batter_var = tk.StringVar(value=self.striker_name)
        self.non_striker_var = tk.StringVar(value=self.non_striker_name)

        ttk.Combobox(
            batter_box, textvariable=self.batter_var, values=names,
            state="readonly", width=23
        ).grid(row=1, column=0, padx=8)

        ttk.Combobox(
            batter_box, textvariable=self.non_striker_var, values=names,
            state="readonly", width=23
        ).grid(row=1, column=1, padx=8)

        tk.Label(self.container, text="Bowler", fg=WHITE, bg=BG).pack(pady=(6, 0))
        self.bowler_var = tk.StringVar(value=bowlers[0] if bowlers else "Bowler")
        ttk.Combobox(
            self.container, textvariable=self.bowler_var,
            values=bowlers or ["Bowler"], state="readonly", width=30
        ).pack()

        tk.Label(self.container, text="Runs off bat", fg=WHITE, bg=BG).pack(pady=(8, 0))
        self.runs_var = tk.IntVar(value=0)
        ttk.Combobox(
            self.container, textvariable=self.runs_var,
            values=[0, 1, 2, 3, 4, 5, 6], state="readonly", width=8
        ).pack()

        row = tk.Frame(self.container, bg=BG)
        row.pack(pady=7)

        tk.Label(row, text="Extra type", fg=WHITE, bg=BG).pack(side="left", padx=4)
        self.extra_var = tk.StringVar(value="")
        ttk.Combobox(
            row, textvariable=self.extra_var,
            values=["", "Wide", "No-ball", "Bye", "Leg-bye"],
            state="readonly", width=12
        ).pack(side="left", padx=4)

        tk.Label(row, text="Extra runs", fg=WHITE, bg=BG).pack(side="left", padx=4)
        self.extra_runs = tk.Entry(row, width=5)
        self.extra_runs.insert(0, "0")
        self.extra_runs.pack(side="left")

        self.wicket_var = tk.BooleanVar(value=False)
        tk.Checkbutton(
            self.container, text="Wicket", variable=self.wicket_var,
            fg=WHITE, bg=BG, selectcolor=PANEL, activebackground=BG
        ).pack()

        self.dismissal_var = tk.StringVar(value="Bowled")
        ttk.Combobox(
            self.container, textvariable=self.dismissal_var,
            values=["Bowled", "Caught", "LBW", "Run out", "Stumped", "Other"],
            state="readonly", width=20
        ).pack(pady=3)

        controls = tk.Frame(self.container, bg=BG)
        controls.pack(pady=8)
        self.button(controls, "Record Ball", self.add_ball, True).pack(side="left", padx=4)
        self.button(controls, "Next Innings", self.next_innings).pack(side="left", padx=4)
        self.button(controls, "Finish Match", self.finish_match).pack(side="left", padx=4)
        self.button(self.container, "Home", self.show_home).pack(pady=5)

        self.update_target_display()

    def update_target_display(self):
        target = self.get_innings_target()
        if target is None:
            self.target_label.config(text="")
            return

        summary = scoring_service.innings_summary(self.current_match, self.current_innings)
        runs_needed = max(0, target - summary["runs"])
        limit = self.setup_data.overs_limit

        if limit is None:
            self.target_label.config(
                text=f"Target: {target}    Runs needed: {runs_needed}"
            )
            return

        balls_left = max(0, limit * 6 - summary["legal_balls"])
        if balls_left:
            required_rate = round(runs_needed / (balls_left / 6), 2)
            self.target_label.config(
                text=f"Target: {target}    Need {runs_needed} from {balls_left} balls    Required RR: {required_rate}"
            )
        else:
            self.target_label.config(
                text=f"Target: {target}    Runs needed: {runs_needed}    Required RR: —"
            )

    def add_ball(self):
        try:
            extra_runs = int(self.extra_runs.get())
            extra_type = self.extra_var.get()
            runs = int(self.runs_var.get())

            if extra_type == "Wide" and runs > 0:
                raise ValueError(
                    "A wide cannot be hit for batter runs. Set Runs off bat to 0. "
                    "Use Extra runs for completed runs on a wide."
                )

            if extra_type in ("Wide", "No-ball") and extra_runs < 1:
                raise ValueError("Wide and No-ball need at least one extra run.")

            striker = self.batter_var.get()
            non_striker = self.non_striker_var.get()
            if striker == non_striker:
                raise ValueError("Striker and non-striker must be different players.")

            before = scoring_service.innings_summary(self.current_match, self.current_innings)
            scoring_service.record_ball(
                self.current_match, self.current_innings, self.batting_team,
                striker, non_striker, self.bowler_var.get(),
                runs, extra_type, extra_runs,
                self.wicket_var.get(),
                self.dismissal_var.get() if self.wicket_var.get() else ""
            )

            # Strike changes for an odd number of completed runs.
            completed_runs = runs + extra_runs
            if extra_type in ("Wide", "No-ball"):
                # Remove the one-run penalty; only completed runs change ends.
                completed_runs = runs + max(0, extra_runs - 1)

            if completed_runs % 2 == 1:
                striker, non_striker = non_striker, striker

            after = scoring_service.innings_summary(self.current_match, self.current_innings)
            # At the end of a completed over, the batters change ends.
            if after["legal_balls"] > before["legal_balls"] and after["legal_balls"] % 6 == 0:
                striker, non_striker = non_striker, striker

            self.striker_name = striker
            self.non_striker_name = non_striker
            self.batter_var.set(striker)
            self.non_striker_var.set(non_striker)

            self.score_label.config(
                text=f'{after["runs"]}/{after["wickets"]}    Overs {after["overs"]}    Run rate {after["run_rate"] if after["run_rate"] is not None else "—"}'
            )
            self.wicket_var.set(False)
            self.extra_runs.delete(0, "end")
            self.extra_runs.insert(0, "0")
            self.update_target_display()

        except (ValueError, TypeError) as error:
            messagebox.showerror("Invalid delivery", str(error), parent=self.root)

    def next_innings(self):
        summary = scoring_service.innings_summary(self.current_match, self.current_innings)
        limit = self.setup_data.overs_limit
        completed = summary["wickets"] >= 10 or (limit is not None and summary["legal_balls"] >= limit * 6)
        if not completed and not messagebox.askyesno(
            "End innings early?",
            "The innings has not reached 10 wickets or its overs limit. End it manually?",
            parent=self.root
        ):
            return
        if self.current_innings >= self.setup_data.innings_per_team * 2:
            messagebox.showinfo("Match innings", "All scheduled innings are complete. Finish the match.", parent=self.root)
            return
        self.current_innings += 1
        self.striker_name = None
        self.non_striker_name = None
        self.show_live()

    def finish_match(self):
        from src.storage.csv_repository import update_match
        update_match(self.current_match, {"status": "Completed"})
        messagebox.showinfo("Match saved", "Match marked as completed. Records are stored in CSV files.")
        self.show_home()

    def show_history(self):
        self.clear()
        self.heading("MATCH HISTORY", "Select a match to view, edit status or delete")
        frame = repo.matches()
        search_row = tk.Frame(self.container, bg=BG)
        search_row.pack(pady=5)
        tk.Label(search_row, text="Search by team or Match ID", fg=WHITE, bg=BG).pack(side="left", padx=5)
        self.history_search = tk.StringVar()
        search_entry = tk.Entry(search_row, textvariable=self.history_search, width=32)
        search_entry.pack(side="left", padx=5)
        self.history_tree = ttk.Treeview(self.container, columns=("id","teams","format","status"), show="headings", height=16)
        for col, title, width in [("id","Match ID",210),("teams","Teams",280),("format","Format",170),("status","Status",120)]:
            self.history_tree.heading(col, text=title)
            self.history_tree.column(col, width=width)
        self.history_tree.pack(padx=20, pady=12, fill="x")
        def populate_history(*_):
            for item in self.history_tree.get_children():
                self.history_tree.delete(item)
            query = self.history_search.get().strip().casefold()
            for _, row in frame.iterrows():
                values = (str(row.match_id), f"{row.host_team} vs {row.visitor_team}", str(row.match_format), str(row.status))
                if not query or query in " ".join(values).casefold():
                    self.history_tree.insert("", "end", values=values)
        self.history_search.trace_add("write", populate_history)
        populate_history()
        actions=tk.Frame(self.container,bg=BG); actions.pack(pady=8)
        self.button(actions,"Edit status",self.edit_status).pack(side="left",padx=4)
        self.button(actions,"Delete match",self.delete_selected).pack(side="left",padx=4)
        self.button(actions,"Back",self.show_home).pack(side="left",padx=4)

    def selected_match_id(self):
        selection = self.history_tree.selection()
        if not selection:
            messagebox.showwarning("Select match", "Select a match first.", parent=self.root)
            return None
        return self.history_tree.item(selection[0], "values")[0]

    def edit_status(self):
        match_id = self.selected_match_id()
        if not match_id:
            return
        current = repo.find_match(match_id)
        value = simpledialog.askstring(
            "Edit match status",
            "Enter status: In Progress, Completed or Reviewed",
            initialvalue=current.get("status", "In Progress"), parent=self.root
        )
        if value is None:
            return
        value = value.strip().title()
        if value not in ("In Progress", "Completed", "Reviewed"):
            messagebox.showerror("Invalid status", "Choose In Progress, Completed or Reviewed.", parent=self.root)
            return
        repo.update_match(match_id, {"status": value})
        self.show_history()

    def delete_selected(self):
        match_id=self.selected_match_id()
        if match_id and messagebox.askyesno("Confirm deletion","Delete this match and its players/deliveries?",parent=self.root):
            repo.delete_match(match_id)
            self.show_history()

    def show_analytics(self):
        self.clear()
        self.heading("ANALYTICS & REPORTS", "Pandas filtering and grouping • NumPy median and percentile")
        fmt = tk.StringVar(value="All")
        picker = ttk.Combobox(
            self.container, textvariable=fmt, state="readonly",
            values=["All", "T20 International", "ODI International", "Test", "Custom Overs"], width=25
        )
        picker.pack(pady=5)
        output = tk.Text(self.container, height=7, width=90, bg=PANEL, fg=WHITE)
        output.pack(pady=8)
        chart_holder = tk.Frame(self.container, bg=BG)
        chart_holder.pack(fill="both", expand=True)
        self.current_report_rows = []

        def refresh():
            for child in chart_holder.winfo_children():
                child.destroy()
            selected = filter_matches(fmt.get())
            output.delete("1.0", "end")
            _, stats = match_summary(fmt.get())
            output.insert("end", f"Matches in selected category: {len(selected)}\n")
            output.insert("end", f"Median runs per innings: {stats['median_runs_per_innings']:.2f}\n")
            output.insert("end", f"90th percentile runs: {stats['ninety_percentile']:.2f}\n")
            self.current_report_rows = []
            if not selected.empty:
                match_id = str(selected.iloc[-1].match_id)
                self.current_report_rows = create_innings_chart(match_id, 1, save=False, return_data=True)
                figure = create_innings_chart(match_id, 1, save=True)
                canvas = FigureCanvasTkAgg(figure, master=chart_holder)
                canvas.draw()
                canvas.get_tk_widget().pack(fill="both", expand=True)
                output.insert("end", f"\nChart and export are for first innings of match {match_id[:8]}.")
            else:
                output.insert("end", "\nNo saved matches in this category.")

        def export_report():
            if not self.current_report_rows:
                messagebox.showwarning("No report", "Refresh a category containing a saved match first.", parent=self.root)
                return
            path = filedialog.asksaveasfilename(
                defaultextension=".csv", filetypes=[("CSV files", "*.csv")],
                initialfile="innings_over_report.csv"
            )
            if path:
                pd.DataFrame(self.current_report_rows).to_csv(path, index=False)
                messagebox.showinfo("Export complete", f"Chart data exported to:\n{path}", parent=self.root)

        self.button(self.container, "Refresh report", refresh, True).pack(pady=4)
        self.button(self.container, "Export chart data CSV", export_report).pack(pady=4)
        self.button(self.container, "Back", self.show_home).pack(pady=4)
        picker.bind("<<ComboboxSelected>>", lambda event: refresh())
        refresh()

    def run(self):
        self.root.mainloop()
