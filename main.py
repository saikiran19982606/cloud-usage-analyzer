# main.py
"""
Main driver for the Azure cloud usage analyzer demo.
"""

from installations import check_dependencies
from accesskeys import get_storage_config
from fetch_usage import fetch_cloud_usage
from transform_usage import summarize_usage
from write_report import write_usage_report_to_blob


def main() -> None:
    print("[main] Starting Azure cloud usage analyzer...")

    # 1. Verify dependencies
    check_dependencies()

    # 2. Get Azure Storage config
    storage_config = get_storage_config()

    # 3. Fetch raw usage (demo)
    raw_usage = fetch_cloud_usage()

    # 4. Summarize usage
    summary = summarize_usage(raw_usage)

    # 5. Write report to Azure Blob
    blob_url = write_usage_report_to_blob(summary, storage_config)
    print(f"[main] Done. Report blob URL: {blob_url}")


if __name__ == "__main__":
    main()