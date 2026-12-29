
import tkinter as tk
from tkinter import ttk


class NewMatchScreen:

    def __init__(self, parent , show_home):

        self.parent = parent
        self.show_home = show_home

        self.frame = tk.Frame(
            self.parent,
            bg="#0B1120"
        )

        self.frame.pack(
            fill="both",
            expand=True
        )

        # Screen Heading
        self.heading = tk.Label(
            self.frame,
            text="CREATE NEW MATCH",
            font=("Arial", 24, "bold"),
            fg="white",
            bg="#0B1120"
        )

        self.heading.pack(pady=30)

        # Host Team
        self.host_label = tk.Label(
            self.frame,
            text="Host Team",
            fg="white",
            bg="#0B1120"
        )
        self.host_label.pack()

        self.host_entry = tk.Entry(
            self.frame,
            font=("Arial", 12),
            width=30
        )
        self.host_entry.pack(pady=5)

        self.host_entry.bind(
            "<KeyRelease>",
            self.update_toss_teams
        )

        # Visitor Team
        self.visitor_label = tk.Label(
            self.frame,
            text="Visitor Team",
            fg="white",
            bg="#0B1120"
        )
        self.visitor_label.pack()

        self.visitor_entry = tk.Entry(
            self.frame,
            font=("Arial", 12),
            width=30
        )
        self.visitor_entry.pack(pady=5)

        self.visitor_entry.bind(
            "<KeyRelease>",
            self.update_toss_teams
        )

        # Match Format
        self.format_label = tk.Label(
            self.frame,
            text="Match Format",
            fg="white",
            bg="#0B1120"
        )
        self.format_label.pack()

        self.format_var = tk.StringVar(
            value="T20 International"
        )

        self.format_dropdown = ttk.Combobox(
            self.frame,
            textvariable=self.format_var,
            values=[
                "T20 International",
                "ODI International",
                "Test",
                "Custom Overs"
            ],
            state="readonly",
            width=27
        )
        self.format_dropdown.pack(pady=5)

        # Overs
        self.overs_label = tk.Label(
            self.frame,
            text="Overs",
            fg="white",
            bg="#0B1120"
        )
        self.overs_label.pack()

        self.overs_entry = tk.Entry(
            self.frame,
            font=("Arial", 12),
            width=30
        )
        self.overs_entry.pack(pady=5)

        # Toss Winner
        self.toss_label = tk.Label(
            self.frame,
            text="Toss Winner",
            fg="white",
            bg="#0B1120"
        )
        self.toss_label.pack()

        self.toss_var = tk.StringVar()

        self.toss_dropdown = ttk.Combobox(
            self.frame,
            textvariable=self.toss_var,
            state="readonly",
            width=27
        )
        self.toss_dropdown.pack(pady=5)

        # Toss Decision
        self.decision_label = tk.Label(
            self.frame,
            text="Toss Decision",
            fg="white",
            bg="#0B1120"
        )
        self.decision_label.pack()

        self.decision_var = tk.StringVar(
            value="Bat"
        )

        self.decision_dropdown = ttk.Combobox(
            self.frame,
            textvariable=self.decision_var,
            values=["Bat", "Bowl"],
            state="readonly",
            width=27
        )
        self.decision_dropdown.pack(pady=5)
        # Start Match Button
        self.start_match_btn = tk.Button(
            self.frame,
            text="START MATCH",
            font=("Arial", 13, "bold"),
            width=20,
            bg="#F5B700",
            fg="#0B1120",
            command=self.start_match
        )

        self.start_match_btn.pack(pady=10)

        # Back Button
        self.back_btn = tk.Button(
            self.frame,
            text="Back",
            command=self.show_home
        )
        self.back_btn.pack(pady=15)

    # Update Toss Winner Dropdown
    def update_toss_teams(self, event=None):

        host_team = self.host_entry.get().strip()
        visitor_team = self.visitor_entry.get().strip()

        teams = []

        if host_team:
            teams.append(host_team)

        if visitor_team and visitor_team not in teams:
            teams.append(visitor_team)

        self.toss_dropdown["values"] = teams

        if self.toss_var.get() not in teams:
            self.toss_var.set("")

    # start match
    def start_match(self):
       print("Start Match button clicked!")
   
