"""Pandas and NumPy analysis for saved cricket match records."""
import numpy as np
import pandas as pd


def innings_dataframe(records):
    """Return one tidy row per innings from saved match dictionaries."""
    rows = []
    for record in records:
        for number, innings in enumerate(record.get("innings", []), start=1):
            rows.append({
                "match_id": record.get("match_id", ""),
                "team_a": record.get("team_a", ""),
                "team_b": record.get("team_b", ""),
                "format": record.get("format", ""),
                "innings_no": number,
                "batting_team": innings.get("batting_team", ""),
                "runs": int(innings.get("total_runs", 0) or 0),
                "wickets": int(innings.get("wickets", 0) or 0),
                "overs": innings.get("overs", "0.0"),
                "result": (record.get("result") or {}).get("result", ""),
            })
    return pd.DataFrame(rows, columns=[
        "match_id", "team_a", "team_b", "format", "innings_no",
        "batting_team", "runs", "wickets", "overs", "result"
    ])


def analyse_innings(records, search_text="", match_format="All"):
    """Filter innings, group by format and calculate NumPy score statistics."""
    frame = innings_dataframe(records)
    if search_text:
        term = search_text.strip().lower()
        mask = frame[["team_a", "team_b", "batting_team", "match_id"]].fillna("").apply(
            lambda column: column.str.lower().str.contains(term, regex=False)
        ).any(axis=1)
        frame = frame.loc[mask]
    if match_format and match_format != "All":
        frame = frame.loc[frame["format"] == match_format]
    grouped = (frame.groupby("format", dropna=False)["runs"]
               .agg(match_innings="count", average_runs="mean", total_runs="sum")
               .reset_index())
    scores = frame["runs"].to_numpy(dtype=float)
    summary = {
        "innings_count": int(len(frame)),
        "average_runs": float(np.mean(scores)) if scores.size else 0.0,
        "median_runs": float(np.median(scores)) if scores.size else 0.0,
        "percentile_90": float(np.percentile(scores, 90)) if scores.size else 0.0,
    }
    return frame, grouped, summary


def cumulative_runs_by_over(innings):
    """Build cumulative team runs at each completed or active over."""
    deliveries = innings.get("deliveries", [])
    cumulative = 0
    legal_balls = 0
    points = []
    last_point_delivery = -1
    for index, delivery in enumerate(deliveries):
        cumulative += int(delivery.get("runs", 0) or 0) + int(delivery.get("extras", 0) or 0)
        if delivery.get("is_legal", True):
            legal_balls += 1
            if legal_balls % 6 == 0:
                points.append((legal_balls // 6, cumulative))
                last_point_delivery = index
    if deliveries and last_point_delivery != len(deliveries) - 1:
        active_over = legal_balls // 6 + 1
        points.append((active_over, cumulative))
    return points
