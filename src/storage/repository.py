"""JSON-backed local match repository."""
import json
import os
from datetime import datetime
from pathlib import Path
from uuid import uuid4

class MatchRepository:
    def __init__(self, path=None):
        if path is not None:
            self.path = Path(path)
        else:
            if os.name == "nt":
                base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
            else:
                base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
            self.path = base / "CricketScoreKeeper" / "matches.json"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists(): self.path.write_text("[]", encoding="utf-8")

    def all(self):
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
        except (OSError, json.JSONDecodeError): return []

    def save(self, record):
        records = self.all()
        record = dict(record)
        record.setdefault("match_id", str(uuid4())[:8].upper())
        record.setdefault("created_at", datetime.now().isoformat(timespec="seconds"))
        records.append(record)
        temp = self.path.with_suffix(".tmp")
        temp.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
        temp.replace(self.path)
        return record
