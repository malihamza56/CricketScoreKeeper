import tkinter as tk


class HomeScreen:

    def __init__(self, parent):

        self.parent = parent

        # Main screen frame
        self.frame = tk.Frame(self.parent,bg="#0B1120")

        self.frame.pack(fill="both",expand=True)

        # Application heading
        self.heading = tk.Label(
            self.frame,
            text="CRICKET LEAGUE SCOREKEEPER",
            font=("Arial", 24, "bold"),
            fg="white",
            bg="#0B1120"
        )

        self.heading.pack(pady=50)

        # New Match button
        self.new_match_btn = tk.Button(
            self.frame,
            text="New Match",
            font=("Arial", 14),
            width=20
        )

        self.new_match_btn.pack(pady=10)

        # Match History button
        self.history_btn = tk.Button(
            self.frame,
            text="Match History",
            font=("Arial", 14),
            width=20
        )

        self.history_btn.pack(pady=10)

        # Analytics button
        self.analytics_btn = tk.Button(
            self.frame,
            text="Analytics",
            font=("Arial", 14),
            width=20
        )

        self.analytics_btn.pack(pady=10)

        # Exit button
        self.exit_btn = tk.Button(
            self.frame,
            text="Exit",
            font=("Arial", 14),
            width=20,
            command=self.parent.winfo_toplevel().destroy
        )

        self.exit_btn.pack(pady=10)