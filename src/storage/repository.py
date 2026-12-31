"""CSV-backed repository for saved cricket match records."""
import csv
import os
import sys
from datetime import datetime
from pathlib import Path
from uuid import uuid4

# Column name -> type used when reading the text back from CSV
MATCH_FIELDS = {"match_id": str, "created_at": str, "format": str, "overs_limit": int,
                "team_a": str, "team_b": str, "toss_winner": str, "toss_decision": str,
                "status": str, "winner": str, "result": str, "margin": int,
                "margin_type": str, "target": int}
PLAYER_FIELDS = {"match_id": str, "team": str, "name": str, "role": str, "team_name": str}
INNINGS_FIELDS = {"match_id": str, "innings_no": int, "batting_team": str, "bowling_team": str,
                  "total_runs": int, "wickets": int, "overs": str, "striker": str,
                  "non_striker": str, "current_bowler": str, "is_completed": bool}
DELIVERY_FIELDS = {"match_id": str, "innings_no": int, "batsman": str, "bowler": str,
                   "runs": int, "extras": int, "extra_type": str, "wicket": bool,
                   "wicket_type": str, "dismissed_batsman": str, "is_legal": bool,
                   "total_runs": int}
FILES = {"players.csv": PLAYER_FIELDS, "innings.csv": INNINGS_FIELDS,
         "deliveries.csv": DELIVERY_FIELDS, "matches.csv": MATCH_FIELDS}
RESULT_KEYS = ("winner", "result", "margin", "margin_type", "target")


def _default_folder():
    if not getattr(sys, "frozen", False):  # running from source
        return Path(__file__).resolve().parents[2] / "data"
    if os.name == "nt":
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    else:
        base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
    # Own subfolder: older app versions left differently shaped CSVs one level up
    return base / "CricketScoreKeeper" / "v3"

def _decode(value, kind):
    if value == "":
        return None
    if kind is bool:
        return value == "True"
    if kind is int:
        return int(float(value))  # spreadsheets may rewrite 5 as 5.0
    return kind(value)


class MatchRepository:
    def __init__(self, folder=None):
        self.folder = Path(folder) if folder is not None else _default_folder()
        self.folder.mkdir(parents=True, exist_ok=True)

    def _read(self, name):
        path = self.folder / name
        if not path.exists():
            return []
        fields = FILES[name]
        with path.open(newline="", encoding="utf-8-sig") as handle:
            return [{key: _decode(row.get(key) or "", kind) for key, kind in fields.items()}
                    for row in csv.DictReader(handle)]

    def _write_all(self, records):
        tables = {name: [] for name in FILES}
        for record in records:
            match_id = record["match_id"]
            tables["matches.csv"].append({**record, **(record.get("result") or {})})
            for team, players in (record.get("players") or {}).items():
                for player in players:
                    tables["players.csv"].append({**player, "match_id": match_id, "team": team})
            for number, innings in enumerate(record.get("innings") or [], 1):
                keys = {"match_id": match_id, "innings_no": number}
                tables["innings.csv"].append({**innings, **keys})
                for delivery in innings.get("deliveries", []):
                    tables["deliveries.csv"].append({**delivery, **keys})
        try:
            # Fail before changing anything if a file is locked (for example, open in Excel)
            for name in FILES:
                if (self.folder / name).exists():
                    with (self.folder / name).open("a"):
                        pass
            for name, fields in FILES.items():
                with (self.folder / (name + ".tmp")).open("w", newline="", encoding="utf-8-sig") as handle:
                    writer = csv.DictWriter(handle, fieldnames=list(fields), extrasaction="ignore")
                    writer.writeheader()
                    writer.writerows(tables[name])
            for name in FILES:
                os.replace(self.folder / (name + ".tmp"), self.folder / name)
        except OSError as error:
            raise ValueError(f"Could not save CSV files. Close them if open in Excel.\n{error}") from error

    def all(self):
        players, innings, deliveries = {}, {}, {}
        for row in self._read("players.csv"):
            match_id, team = row.pop("match_id"), row.pop("team")
            players.setdefault(match_id, {}).setdefault(team, []).append(row)
        for row in self._read("deliveries.csv"):
            key = (row.pop("match_id"), row.pop("innings_no"))
            deliveries.setdefault(key, []).append(row)
        for row in self._read("innings.csv"):
            match_id, number = row.pop("match_id"), row.pop("innings_no")
            row["deliveries"] = deliveries.get((match_id, number), [])
            innings.setdefault(match_id, []).append(row)
        records = []
        for row in self._read("matches.csv"):
            result = {key: row.pop(key) for key in RESULT_KEYS}
            if result["target"] is None:
                del result["target"]
            row["result"] = result if result["result"] else None
            row["players"] = players.get(row["match_id"], {})
            row["innings"] = innings.get(row["match_id"], [])
            records.append(row)
        return records

    def save(self, record):
        saved = dict(record)
        saved.setdefault("match_id", str(uuid4())[:8].upper())
        saved.setdefault("created_at", datetime.now().isoformat(timespec="seconds"))
        records = self.all()
        if any(r["match_id"] == saved["match_id"] for r in records):
            raise ValueError("A match with this ID is already saved.")
        self._write_all(records + [saved])
        return saved

    def update(self, match_id, changes):
        records = self.all()
        record = next((r for r in records if r["match_id"] == match_id), None)
        if record is None:
            raise ValueError("Saved match was not found.")
        record.update(changes)
        self._write_all(records)
        return record

    def delete(self, match_id):
        records = self.all()
        remaining = [r for r in records if r["match_id"] != match_id]
        if len(remaining) == len(records):
            raise ValueError("Saved match was not found.")
        self._write_all(remaining)
        return True
