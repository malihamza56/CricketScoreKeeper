"""Cricket League Scorekeeper - UI Prototype V1.

This version implements the Tkinter presentation layer and screen navigation.
It deliberately does not connect to CSV storage, match services, scoring rules,
or analytics calculations. Those are reserved for the student's independent tasks.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable


# ---------------------------------------------------------------------------
# Theme
# ---------------------------------------------------------------------------
BG = "#0B1120"
SIDEBAR = "#0E1729"
PANEL = "#162238"
PANEL_ALT = "#1B2A43"
BORDER = "#263852"
GOLD = "#F5B700"
GOLD_HOVER = "#FFD34D"
WHITE = "#F5F7FA"
MUTED = "#9AAAC0"
GREEN = "#35C98A"
BLUE = "#62B5F5"
RED = "#F16D75"
FONT = "Segoe UI"


class ScoreKeeperApp:
    """Main window and navigation controller for the UI-only V1 prototype."""

    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Cricket League Scorekeeper | V1")
        self.root.geometry("1280x820")
        self.root.minsize(1080, 700)
        self.root.configure(bg=BG)
        self.root.protocol("WM_DELETE_WINDOW", self.confirm_exit)

        self.current_screen = "Dashboard"
        self.match_setup: dict[str, object] = {}
        self.player_entries: dict[str, list[ttk.Entry]] = {}
        self.player_count = 11
        self._configure_styles()

        self.shell = ttk.Frame(self.root, style="App.TFrame")
        self.shell.pack(fill="both", expand=True)
        self.sidebar = ttk.Frame(self.shell, style="Sidebar.TFrame", width=238)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        self.main_area = ttk.Frame(self.shell, style="App.TFrame")
        self.main_area.pack(side="right", fill="both", expand=True)

        self._build_sidebar()
        self._build_header()
        self.content = ttk.Frame(self.main_area, style="App.TFrame", padding=(28, 22, 28, 24))
        self.content.pack(fill="both", expand=True)
        self.show_dashboard()

    # ----- shared shell and styling ----------------------------------------
    def _configure_styles(self) -> None:
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("App.TFrame", background=BG)
        style.configure("Sidebar.TFrame", background=SIDEBAR)
        style.configure("Panel.TFrame", background=PANEL)
        style.configure("PanelAlt.TFrame", background=PANEL_ALT)
        style.configure("TLabel", background=BG, foreground=WHITE, font=(FONT, 10))
        style.configure("Muted.TLabel", background=BG, foreground=MUTED, font=(FONT, 9))
        style.configure("Panel.TLabel", background=PANEL, foreground=WHITE, font=(FONT, 10))
        style.configure("PanelMuted.TLabel", background=PANEL, foreground=MUTED, font=(FONT, 9))
        style.configure("Title.TLabel", background=BG, foreground=WHITE, font=(FONT, 23, "bold"))
        style.configure("Subtitle.TLabel", background=BG, foreground=MUTED, font=(FONT, 10))
        style.configure("CardTitle.TLabel", background=PANEL, foreground=MUTED, font=(FONT, 9, "bold"))
        style.configure("CardValue.TLabel", background=PANEL, foreground=WHITE, font=(FONT, 22, "bold"))
        style.configure("SidebarTitle.TLabel", background=SIDEBAR, foreground=GOLD, font=(FONT, 15, "bold"))
        style.configure("SidebarSub.TLabel", background=SIDEBAR, foreground=MUTED, font=(FONT, 8))
        style.configure("Nav.TButton", background=SIDEBAR, foreground=WHITE, borderwidth=0,
                        padding=(15, 11), anchor="w", font=(FONT, 10))
        style.map("Nav.TButton", background=[("active", PANEL_ALT)], foreground=[("active", GOLD)])
        style.configure("Primary.TButton", background=GOLD, foreground=BG, borderwidth=0,
                        padding=(16, 10), font=(FONT, 10, "bold"))
        style.map("Primary.TButton", background=[("active", GOLD_HOVER), ("disabled", "#74652D")])
        style.configure("Secondary.TButton", background=PANEL_ALT, foreground=WHITE, borderwidth=0,
                        padding=(14, 9), font=(FONT, 10, "bold"))
        style.map("Secondary.TButton", background=[("active", "#304361")])
        style.configure("Danger.TButton", background="#512832", foreground="#FFDCE0", borderwidth=0,
                        padding=(14, 9), font=(FONT, 10, "bold"))
        style.configure("TEntry", fieldbackground="#101B2D", foreground=WHITE, insertcolor=WHITE,
                        bordercolor=BORDER, padding=8)
        style.configure("TCombobox", fieldbackground="#101B2D", background="#101B2D",
                        foreground=WHITE, arrowcolor=GOLD, padding=7)
        style.map("TCombobox", fieldbackground=[("readonly", "#101B2D")],
                  foreground=[("readonly", WHITE)])
        style.configure("TSpinbox", fieldbackground="#101B2D", foreground=WHITE, padding=7)
        style.configure("Treeview", background="#101B2D", fieldbackground="#101B2D",
                        foreground=WHITE, rowheight=34, borderwidth=0, font=(FONT, 9))
        style.configure("Treeview.Heading", background=PANEL_ALT, foreground=GOLD,
                        font=(FONT, 9, "bold"), relief="flat", padding=9)
        style.map("Treeview", background=[("selected", "#314A6D")])
        style.configure("TNotebook", background=BG, borderwidth=0)

    def _build_sidebar(self) -> None:
        brand = ttk.Frame(self.sidebar, style="Sidebar.TFrame", padding=(20, 24, 16, 20))
        brand.pack(fill="x")
        ttk.Label(brand, text="CL", style="SidebarTitle.TLabel", font=(FONT, 25, "bold")).pack(anchor="w")
        ttk.Label(brand, text="CRICKET LEAGUE", style="SidebarTitle.TLabel").pack(anchor="w", pady=(3, 0))
        ttk.Label(brand, text="SCOREKEEPER  •  DESKTOP", style="SidebarSub.TLabel").pack(anchor="w", pady=(5, 0))
        ttk.Separator(self.sidebar).pack(fill="x", padx=16, pady=(4, 18))

        self.nav_buttons: dict[str, ttk.Button] = {}
        items = [
            ("Dashboard", "⌂  Dashboard", self.show_dashboard),
            ("New Match", "+  Start New Match", self.show_match_setup),
            ("Match History", "▤  Match History", self.show_history),
            ("Analytics", "▥  Analytics & Reports", self.show_analytics),
        ]
        for key, label, command in items:
            button = ttk.Button(self.sidebar, text=label, style="Nav.TButton",
                                command=command)
            button.pack(fill="x", padx=10, pady=3)
            self.nav_buttons[key] = button

        spacer = ttk.Frame(self.sidebar, style="Sidebar.TFrame")
        spacer.pack(fill="both", expand=True)
        ttk.Separator(self.sidebar).pack(fill="x", padx=16, pady=12)
        ttk.Label(self.sidebar, text="VERSION 1.0  •  UI PREVIEW", style="SidebarSub.TLabel").pack(
            anchor="w", padx=20, pady=(0, 5))
        ttk.Button(self.sidebar, text="↗  Exit Application", style="Nav.TButton",
                   command=self.confirm_exit).pack(fill="x", padx=10, pady=(0, 18))

    def _build_header(self) -> None:
        header = ttk.Frame(self.main_area, style="App.TFrame", padding=(28, 18, 28, 14))
        header.pack(fill="x")
        left = ttk.Frame(header, style="App.TFrame")
        left.pack(side="left", fill="x", expand=True)
        self.breadcrumb = ttk.Label(left, text="WORKSPACE  /  DASHBOARD", style="Muted.TLabel")
        self.breadcrumb.pack(anchor="w")
        self.header_title = ttk.Label(left, text="Welcome back", style="Title.TLabel", font=(FONT, 16, "bold"))
        self.header_title.pack(anchor="w", pady=(5, 0))
        ttk.Label(header, text="OFFLINE DESKTOP APPLICATION", style="Muted.TLabel").pack(side="right", anchor="center")
        ttk.Separator(self.main_area).pack(fill="x", padx=28)

    def _clear_content(self) -> None:
        for child in self.content.winfo_children():
            child.destroy()

    def _set_screen(self, name: str, title: str, breadcrumb: str | None = None) -> None:
        self.current_screen = name
        self.header_title.configure(text=title)
        self.breadcrumb.configure(text=breadcrumb or f"WORKSPACE  /  {name.upper()}")
        self._clear_content()

    def _page_heading(self, title: str, subtitle: str) -> None:
        ttk.Label(self.content, text=title, style="Title.TLabel").pack(anchor="w")
        ttk.Label(self.content, text=subtitle, style="Subtitle.TLabel").pack(anchor="w", pady=(5, 18))

    def _panel(self, parent: tk.Misc, padding: int = 18) -> ttk.Frame:
        frame = ttk.Frame(parent, style="Panel.TFrame", padding=padding)
        return frame

    def _field(self, parent: tk.Misc, label: str, variable: tk.StringVar | None = None,
               values: tuple[str, ...] | None = None, width: int = 34,
               default: str = "") -> ttk.Entry | ttk.Combobox:
        wrap = ttk.Frame(parent, style="Panel.TFrame")
        wrap.pack(fill="x", pady=(0, 13))
        ttk.Label(wrap, text=label, style="Panel.TLabel", font=(FONT, 9, "bold")).pack(anchor="w", pady=(0, 6))
        if values is not None:
            widget = ttk.Combobox(wrap, textvariable=variable, values=values,
                                  state="readonly", width=width)
        else:
            widget = ttk.Entry(wrap, textvariable=variable, width=width)
            if default:
                widget.insert(0, default)
        widget.pack(fill="x")
        return widget

    def _button_row(self, parent: tk.Misc) -> ttk.Frame:
        row = ttk.Frame(parent, style="App.TFrame")
        row.pack(fill="x", pady=(16, 0))
        return row

    def _notice(self, parent: tk.Misc, text: str) -> None:
        note = ttk.Frame(parent, style="PanelAlt.TFrame", padding=(13, 10))
        note.pack(fill="x", pady=(12, 0))
        ttk.Label(note, text=text, background=PANEL_ALT, foreground=BLUE,
                  font=(FONT, 9), wraplength=760).pack(anchor="w")

    # ----- dashboard --------------------------------------------------------
    def show_dashboard(self) -> None:
        self._set_screen("Dashboard", "Welcome to Scorekeeper", "WORKSPACE  /  DASHBOARD")
        self._page_heading("Matchday at a glance", "Set up a match, review saved records, or explore performance reports.")

        cards = ttk.Frame(self.content, style="App.TFrame")
        cards.pack(fill="x")
        for title, value, foot in [
            ("TOTAL MATCHES", "—", "Available after storage integration"),
            ("MATCHES COMPLETED", "—", "No records loaded in UI preview"),
            ("ACTIVE MATCHES", "—", "Live match data not connected"),
        ]:
            card = self._panel(cards, 17)
            card.pack(side="left", fill="both", expand=True, padx=(0, 12))
            ttk.Label(card, text=title, style="CardTitle.TLabel").pack(anchor="w")
            ttk.Label(card, text=value, style="CardValue.TLabel").pack(anchor="w", pady=(8, 4))
            ttk.Label(card, text=foot, style="PanelMuted.TLabel", wraplength=230).pack(anchor="w")

        section = ttk.Frame(self.content, style="App.TFrame")
        section.pack(fill="both", expand=True, pady=(22, 0))
        left = self._panel(section, 20)
        left.pack(side="left", fill="both", expand=True, padx=(0, 12))
        ttk.Label(left, text="QUICK ACTIONS", style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(left, text="What would you like to do?", style="Panel.TLabel",
                  font=(FONT, 15, "bold")).pack(anchor="w", pady=(9, 15))
        ttk.Button(left, text="＋  Create a New Match", style="Primary.TButton",
                   command=self.show_match_setup).pack(fill="x", pady=5)
        ttk.Button(left, text="▤  Browse Match History", style="Secondary.TButton",
                   command=self.show_history).pack(fill="x", pady=5)
        ttk.Button(left, text="▥  Open Analytics & Reports", style="Secondary.TButton",
                   command=self.show_analytics).pack(fill="x", pady=5)

        right = self._panel(section, 20)
        right.pack(side="right", fill="both", expand=True)
        ttk.Label(right, text="RECENT ACTIVITY", style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(right, text="Your match records will appear here", style="Panel.TLabel",
                  font=(FONT, 13, "bold")).pack(anchor="w", pady=(10, 6))
        ttk.Label(right, text="The current V1 is a presentation-layer draft. CSV storage and match services will be connected in later development tasks.",
                  style="PanelMuted.TLabel", wraplength=400, justify="left").pack(anchor="w")
        self._notice(self.content, "UI VERSION 1 — Navigation and screen layouts are ready. Match calculations, file operations and report generation are intentionally not connected yet.")

    # ----- new match setup --------------------------------------------------
    def show_match_setup(self) -> None:
        self._set_screen("New Match", "Create a New Match", "MATCH CENTRE  /  NEW MATCH")
        self._page_heading("Match configuration", "Enter the match details before registering the playing squads.")
        outer = ttk.Frame(self.content, style="App.TFrame")
        outer.pack(fill="both", expand=True)
        form = self._panel(outer, 22)
        form.pack(side="left", fill="both", expand=True, padx=(0, 14))
        side = self._panel(outer, 22)
        side.pack(side="right", fill="y")
        side.configure(width=270)
        side.pack_propagate(False)

        self.host_var = tk.StringVar()
        self.visitor_var = tk.StringVar()
        self.format_var = tk.StringVar(value="T20 International")
        self.overs_var = tk.StringVar(value="20")
        self.player_count_var = tk.StringVar(value="11")
        self.toss_var = tk.StringVar(value="")
        self.decision_var = tk.StringVar(value="Bat")

        grid = ttk.Frame(form, style="Panel.TFrame")
        grid.pack(fill="x")
        col1 = ttk.Frame(grid, style="Panel.TFrame")
        col1.pack(side="left", fill="x", expand=True, padx=(0, 12))
        col2 = ttk.Frame(grid, style="Panel.TFrame")
        col2.pack(side="right", fill="x", expand=True, padx=(12, 0))
        self._field(col1, "HOST / HOME TEAM", self.host_var)
        self._field(col2, "VISITOR / AWAY TEAM", self.visitor_var)
        self._field(col1, "MATCH FORMAT", self.format_var,
                    ("T20 International", "ODI International", "Test", "Custom Overs"))
        self.overs_entry = self._field(col2, "OVERS LIMIT  (OPTIONAL FOR TEST)", self.overs_var)
        self._field(col1, "PLAYERS PER TEAM", self.player_count_var,
                    ("2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15"))
        self.toss_combo = self._field(col2, "TOSS WINNER", self.toss_var, ())
        self._field(col1, "TOSS DECISION", self.decision_var, ("Bat", "Bowl"))

        self.host_var.trace_add("write", self._refresh_toss_options)
        self.visitor_var.trace_add("write", self._refresh_toss_options)
        self.format_var.trace_add("write", self._format_changed)
        self._format_changed()

        ttk.Label(side, text="MATCH SETUP GUIDE", style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(side, text="Before you continue", style="Panel.TLabel",
                  font=(FONT, 14, "bold")).pack(anchor="w", pady=(10, 12))
        for line in [
            "• Team names must be different.",
            "• Select a toss winner after entering both teams.",
            "• Limited-overs formats require a valid overs limit.",
            "• Test overs may be left blank.",
            "• Select between 2 and 15 players per team.",
        ]:
            ttk.Label(side, text=line, style="PanelMuted.TLabel", wraplength=220,
                      justify="left").pack(anchor="w", pady=5)

        actions = self._button_row(form)
        ttk.Button(actions, text="← Back to Dashboard", style="Secondary.TButton",
                   command=self.show_dashboard).pack(side="left")
        ttk.Button(actions, text="Continue to Players  →", style="Primary.TButton",
                   command=self._continue_to_players).pack(side="right")

    def _refresh_toss_options(self, *_: object) -> None:
        teams = [name.strip() for name in (self.host_var.get(), self.visitor_var.get()) if name.strip()]
        self.toss_combo.configure(values=teams)
        if self.toss_var.get() not in teams:
            self.toss_var.set("")

    def _format_changed(self, *_: object) -> None:
        if not hasattr(self, "overs_var"):
            return
        if self.format_var.get() == "Test":
            self.overs_var.set("")
            if self.overs_entry:
                self.overs_entry.configure(state="normal")
        else:
            defaults = {"T20 International": "20", "ODI International": "50", "Custom Overs": ""}
            if not self.overs_var.get():
                self.overs_var.set(defaults.get(self.format_var.get(), ""))
            if self.overs_entry:
                self.overs_entry.configure(state="normal")

    def _continue_to_players(self) -> None:
        host = self.host_var.get().strip()
        visitor = self.visitor_var.get().strip()
        fmt = self.format_var.get()
        overs_text = self.overs_var.get().strip()
        if not host or not visitor:
            messagebox.showerror("Missing team name", "Enter both team names to continue.", parent=self.root)
            return
        if host.casefold() == visitor.casefold():
            messagebox.showerror("Duplicate teams", "Host and visitor team names must be different.", parent=self.root)
            return
        if self.toss_var.get() not in (host, visitor):
            messagebox.showerror("Toss winner required", "Select one of the two teams as the toss winner.", parent=self.root)
            return
        if fmt != "Test":
            try:
                overs = int(overs_text)
                if overs < 1:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Invalid overs", "Enter a positive whole-number overs limit.", parent=self.root)
                return
        elif overs_text:
            try:
                if int(overs_text) < 1:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Invalid overs", "Test overs must be blank or a positive whole number.", parent=self.root)
                return
        self.player_count = int(self.player_count_var.get())
        self.match_setup = {
            "host_team": host, "visitor_team": visitor, "match_format": fmt,
            "overs_limit": int(overs_text) if overs_text else None,
            "players_per_team": self.player_count, "toss_winner": self.toss_var.get(),
            "toss_decision": self.decision_var.get(),
        }
        self.show_player_registration()

    # ----- player registration ---------------------------------------------
    def show_player_registration(self) -> None:
        self._set_screen("Player Registration", "Register Playing Squads", "MATCH CENTRE  /  PLAYER REGISTRATION")
        self._page_heading("Player registration", "Enter the player names for both teams. This V1 screen collects UI input only.")
        canvas = tk.Canvas(self.content, bg=BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content, orient="vertical", command=canvas.yview)
        scroll_frame = ttk.Frame(canvas, style="App.TFrame")
        scroll_frame.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.player_entries = {}
        teams = [self.match_setup["host_team"], self.match_setup["visitor_team"]]
        for team in teams:
            panel = self._panel(scroll_frame, 18)
            panel.pack(fill="x", pady=(0, 14))
            ttk.Label(panel, text=str(team).upper(), style="CardTitle.TLabel").pack(anchor="w", pady=(0, 10))
            entries: list[ttk.Entry] = []
            for start in range(0, self.player_count, 2):
                row = ttk.Frame(panel, style="Panel.TFrame")
                row.pack(fill="x", pady=4)
                for offset in range(2):
                    number = start + offset + 1
                    if number > self.player_count:
                        break
                    cell = ttk.Frame(row, style="Panel.TFrame")
                    cell.pack(side="left", fill="x", expand=True, padx=(0, 10) if offset == 0 else (10, 0))
                    ttk.Label(cell, text=f"PLAYER {number:02d}", style="PanelMuted.TLabel").pack(anchor="w", pady=(0, 4))
                    entry = ttk.Entry(cell)
                    entry.insert(0, f"{team} Player {number}")
                    entry.pack(fill="x")
                    entries.append(entry)
            self.player_entries[str(team)] = entries

        actions = self._button_row(scroll_frame)
        ttk.Button(actions, text="← Back to Setup", style="Secondary.TButton",
                   command=self.show_match_setup).pack(side="left")
        ttk.Button(actions, text="Open Live Scoring  →", style="Primary.TButton",
                   command=self._open_live_preview).pack(side="right")

    def _open_live_preview(self) -> None:
        for team, entries in self.player_entries.items():
            names = [entry.get().strip() for entry in entries]
            if any(not name for name in names):
                messagebox.showerror("Missing player name", f"Please complete every player name for {team}.", parent=self.root)
                return
            if len({name.casefold() for name in names}) != len(names):
                messagebox.showerror("Duplicate player names", f"Player names must be unique within {team}.", parent=self.root)
                return
        self.preview_players = {team: [entry.get().strip() for entry in entries]
                                for team, entries in self.player_entries.items()}
        self.show_live_scoring()

    # ----- live scoring UI --------------------------------------------------
    def show_live_scoring(self) -> None:
        self._set_screen("Live Scoring", "Live Match Scoring", "MATCH CENTRE  /  LIVE SCORING")
        host = str(self.match_setup["host_team"])
        visitor = str(self.match_setup["visitor_team"])
        self._page_heading(f"{host}  vs  {visitor}",
                           f"{self.match_setup['match_format']}  •  Innings 1  •  UI preview mode")

        score = self._panel(self.content, 20)
        score.pack(fill="x", pady=(0, 15))
        top = ttk.Frame(score, style="Panel.TFrame")
        top.pack(fill="x")
        ttk.Label(top, text="CURRENT INNINGS", style="CardTitle.TLabel").pack(side="left")
        ttk.Label(top, text=f"BATTING: {host}", background=PANEL, foreground=GOLD,
                  font=(FONT, 9, "bold")).pack(side="right")
        scoreline = ttk.Frame(score, style="Panel.TFrame")
        scoreline.pack(fill="x", pady=(10, 0))
        ttk.Label(scoreline, text="0/0", background=PANEL, foreground=WHITE,
                  font=(FONT, 34, "bold")).pack(side="left")
        ttk.Label(scoreline, text="OVERS  0.0     RUN RATE  —     TARGET  —",
                  background=PANEL, foreground=MUTED, font=(FONT, 10, "bold")).pack(side="left", padx=28)

        body = ttk.Frame(self.content, style="App.TFrame")
        body.pack(fill="both", expand=True)
        left = self._panel(body, 18)
        left.pack(side="left", fill="both", expand=True, padx=(0, 12))
        right = self._panel(body, 18)
        right.pack(side="right", fill="both", expand=True)
        ttk.Label(left, text="DELIVERY INPUT", style="CardTitle.TLabel").pack(anchor="w", pady=(0, 12))
        batters = self.preview_players.get(host, [])
        bowl_team = visitor
        bowlers = self.preview_players.get(bowl_team, [])
        self.live_striker = tk.StringVar(value=batters[0] if batters else "")
        self.live_non_striker = tk.StringVar(value=batters[1] if len(batters) > 1 else "")
        self.live_bowler = tk.StringVar(value=bowlers[0] if bowlers else "")
        self._field(left, "STRIKER", self.live_striker, tuple(batters))
        self._field(left, "NON-STRIKER", self.live_non_striker, tuple(batters))
        self._field(left, "BOWLER", self.live_bowler, tuple(bowlers))
        ttk.Label(left, text="RUNS OFF BAT", style="Panel.TLabel", font=(FONT, 9, "bold")).pack(anchor="w", pady=(2, 7))
        runrow = ttk.Frame(left, style="Panel.TFrame")
        runrow.pack(fill="x")
        self.runs_preview = tk.StringVar(value="0")
        for run in ("0", "1", "2", "3", "4", "6"):
            ttk.Radiobutton(runrow, text=run, value=run, variable=self.runs_preview).pack(side="left", padx=(0, 9))
        self.extra_preview = tk.StringVar(value="None")
        self.extra_runs_preview = tk.StringVar(value="0")
        self.dismissal_preview = tk.StringVar(value="Bowled")
        self._field(left, "EXTRA TYPE", self.extra_preview,
                    ("None", "Wide", "No-ball", "Bye", "Leg-bye"))
        self._field(left, "EXTRA RUNS", self.extra_runs_preview)
        self.wicket_preview = tk.BooleanVar(value=False)
        ttk.Checkbutton(left, text="Wicket on this delivery", variable=self.wicket_preview).pack(anchor="w", pady=5)
        self._field(left, "DISMISSAL TYPE", self.dismissal_preview,
                    ("Bowled", "Caught", "LBW", "Run out", "Stumped", "Other"))
        ttk.Button(left, text="Record Delivery  →", style="Primary.TButton",
                   command=lambda: self._pending_feature("Delivery recording and scoring calculations")).pack(fill="x", pady=(8, 0))

        ttk.Label(right, text="INNINGS SCORECARD", style="CardTitle.TLabel").pack(anchor="w", pady=(0, 12))
        columns = ("batter", "runs", "balls", "status")
        tree = ttk.Treeview(right, columns=columns, show="headings", height=8)
        for col, title, width in [("batter", "BATTER", 180), ("runs", "R", 45), ("balls", "B", 45), ("status", "STATUS", 100)]:
            tree.heading(col, text=title)
            tree.column(col, width=width, anchor="w" if col in ("batter", "status") else "center")
        for batter in batters[:2]:
            tree.insert("", "end", values=(batter, "—", "—", "Not started"))
        tree.pack(fill="x")
        ttk.Label(right, text="BOWLING", style="CardTitle.TLabel").pack(anchor="w", pady=(18, 8))
        ttk.Label(right, text="Bowler statistics will populate after scoring is connected.",
                  style="PanelMuted.TLabel", wraplength=420).pack(anchor="w")
        self._notice(self.content, "Preview only: delivery recording, strike rotation, innings progression and match saving are not connected in this AI-assisted UI draft.")

        actions = self._button_row(self.content)
        ttk.Button(actions, text="← Back to Home", style="Secondary.TButton",
                   command=self.show_dashboard).pack(side="left")
        ttk.Button(actions, text="Next Innings", style="Secondary.TButton",
                   command=lambda: self._pending_feature("Innings progression")).pack(side="right", padx=(8, 0))
        ttk.Button(actions, text="Finish Match", style="Danger.TButton",
                   command=lambda: self._pending_feature("Match completion and persistence")).pack(side="right")

    # ----- match history ----------------------------------------------------
    def show_history(self) -> None:
        self._set_screen("Match History", "Match History", "MATCH CENTRE  /  SAVED MATCHES")
        self._page_heading("Your match archive", "Search and manage saved match records. Storage integration is pending.")
        panel = self._panel(self.content, 18)
        panel.pack(fill="both", expand=True)
        toolbar = ttk.Frame(panel, style="Panel.TFrame")
        toolbar.pack(fill="x", pady=(0, 14))
        ttk.Label(toolbar, text="SEARCH", style="PanelMuted.TLabel").pack(side="left", padx=(0, 10))
        self.history_query = tk.StringVar()
        search = ttk.Entry(toolbar, textvariable=self.history_query, width=36)
        search.pack(side="left")
        ttk.Button(toolbar, text="Clear", style="Secondary.TButton",
                   command=lambda: self.history_query.set("")).pack(side="left", padx=8)
        ttk.Label(toolbar, text="0 MATCHES", background=PANEL, foreground=MUTED,
                  font=(FONT, 9, "bold")).pack(side="right")
        tree = ttk.Treeview(panel, columns=("id", "teams", "format", "date", "status"), show="headings", height=12)
        for col, title, width in [
            ("id", "MATCH ID", 150), ("teams", "TEAMS", 280), ("format", "FORMAT", 160),
            ("date", "DATE", 130), ("status", "STATUS", 120),
        ]:
            tree.heading(col, text=title)
            tree.column(col, width=width, anchor="w")
        tree.pack(fill="both", expand=True)
        empty = ttk.Frame(panel, style="Panel.TFrame", padding=22)
        empty.pack(fill="x", pady=(12, 0))
        ttk.Label(empty, text="No match records to display", style="Panel.TLabel",
                  font=(FONT, 12, "bold")).pack()
        ttk.Label(empty, text="Once the CSV repository is connected, saved matches will appear in this table.",
                  style="PanelMuted.TLabel").pack(pady=(5, 0))
        actions = self._button_row(panel)
        ttk.Button(actions, text="Edit Status", style="Secondary.TButton",
                   command=lambda: self._pending_feature("Match status editing")).pack(side="left")
        ttk.Button(actions, text="Delete Match", style="Danger.TButton",
                   command=lambda: self._pending_feature("Match deletion and confirmation")).pack(side="left", padx=8)
        ttk.Button(actions, text="Back to Dashboard", style="Primary.TButton",
                   command=self.show_dashboard).pack(side="right")

    # ----- analytics --------------------------------------------------------
    def show_analytics(self) -> None:
        self._set_screen("Analytics", "Analytics & Reports", "INSIGHTS  /  ANALYTICS & REPORTS")
        self._page_heading("Performance overview", "Filter match formats and review statistical summaries and innings charts.")
        filter_panel = self._panel(self.content, 16)
        filter_panel.pack(fill="x", pady=(0, 14))
        ttk.Label(filter_panel, text="MATCH FORMAT", style="PanelMuted.TLabel").pack(side="left", padx=(0, 12))
        self.analytics_format = tk.StringVar(value="All Formats")
        ttk.Combobox(filter_panel, textvariable=self.analytics_format, state="readonly", width=24,
                     values=("All Formats", "T20 International", "ODI International", "Test", "Custom Overs")).pack(side="left")
        ttk.Button(filter_panel, text="Refresh", style="Primary.TButton",
                   command=lambda: self._pending_feature("Analytics calculation and chart refresh")).pack(side="right")

        cards = ttk.Frame(self.content, style="App.TFrame")
        cards.pack(fill="x")
        for label, value in [("MATCHES ANALYSED", "—"), ("MEDIAN RUNS / INNINGS", "—"), ("90TH PERCENTILE", "—")]:
            card = self._panel(cards, 16)
            card.pack(side="left", fill="both", expand=True, padx=(0, 12))
            ttk.Label(card, text=label, style="CardTitle.TLabel").pack(anchor="w")
            ttk.Label(card, text=value, style="CardValue.TLabel").pack(anchor="w", pady=(7, 0))

        chart = self._panel(self.content, 18)
        chart.pack(fill="both", expand=True, pady=(16, 0))
        ttk.Label(chart, text="INNINGS RUNS OVERVIEW", style="CardTitle.TLabel").pack(anchor="w")
        canvas = tk.Canvas(chart, height=220, bg="#101B2D", highlightthickness=0)
        canvas.pack(fill="both", expand=True, pady=(12, 0))
        canvas.create_text(420, 100, text="CHART PREVIEW", fill=MUTED, font=(FONT, 16, "bold"))
        canvas.create_text(420, 130, text="Chart will render when match data and analytics services are connected.",
                           fill=MUTED, font=(FONT, 9))
        actions = self._button_row(self.content)
        ttk.Button(actions, text="Export Chart Data CSV", style="Secondary.TButton",
                   command=lambda: self._pending_feature("CSV report export")).pack(side="left")
        ttk.Button(actions, text="Back to Dashboard", style="Primary.TButton",
                   command=self.show_dashboard).pack(side="right")

    # ----- common actions ---------------------------------------------------
    def _pending_feature(self, feature: str) -> None:
        messagebox.showinfo(
            "Integration pending",
            f"{feature} is represented in the V1 interface but is not connected yet.\n\n"
            "This is intentional: the remaining application logic is reserved for the independent development tasks.",
            parent=self.root,
        )

    def confirm_exit(self) -> None:
        if messagebox.askyesno("Exit Scorekeeper", "Are you sure you want to close the application?", parent=self.root):
            self.root.destroy()

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    ScoreKeeperApp().run()
