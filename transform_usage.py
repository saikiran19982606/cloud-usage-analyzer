# transform_usage.py
"""
Summarize raw Azure usage into a minimal report structure.
"""

from typing import Dict


def summarize_usage(raw_usage: Dict[str, float]) -> Dict[str, float]:
    print("[transform_usage] Summarizing usage...")

    total = sum(raw_usage.values())
    if total == 0:
        summary = {"total_hours": 0.0, "azure_pct": 0.0}
    else:
        summary = {
            "total_hours": total,
            "azure_pct": 100.0,  # all usage is Azure in this demo
        }

    print(f"[transform_usage] Summary: {summary}")
    return summary