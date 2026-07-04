# fetch_usage.py
"""
Fake Azure usage fetcher.
In real life this would call Azure Monitor, Cost Management, etc.
"""

from typing import Dict


def fetch_cloud_usage() -> Dict[str, float]:
    print("[fetch_usage] Fetching Azure usage (demo)...")
    usage = {
        "azure_compute_hours": 123.4,
    }
    print(f"[fetch_usage] Raw usage: {usage}")
    return usage