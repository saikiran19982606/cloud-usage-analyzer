# write_report.py
"""
Write the summarized usage to Azure Blob Storage.
"""

from typing import Dict
from datetime import datetime

from azure.storage.blob import BlobServiceClient  # type: ignore

from accesskeys import AzureStorageConfig


def write_usage_report_to_blob(
    summary: Dict[str, float],
    storage_config: AzureStorageConfig,
) -> str:
    print("[write_report] Connecting to Azure Blob Storage...")

    account_url = f"https://{storage_config.account_name}.blob.core.windows.net"
    blob_service_client = BlobServiceClient(
        account_url=account_url,
        credential=storage_config.account_key,
    )

    container_client = blob_service_client.get_container_client(
        storage_config.container_name
    )
    # Create container if it doesn't exist
    try:
        container_client.create_container()
        print(f"[write_report] Created container '{storage_config.container_name}'.")
    except Exception:
        # Likely already exists; ignore
        print(f"[write_report] Container '{storage_config.container_name}' exists.")

    now_str = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")
    blob_name = f"cloud_usage_report_{now_str}.txt"

    lines = [
        "CLOUD USAGE REPORT (AZURE DEMO)",
        "--------------------------------",
        f"Total compute hours: {summary.get('total_hours', 0.0):.1f}",
        f"Azure: {summary.get('azure_pct', 0.0):.1f} %",
        "",
    ]
    data = "\n".join(lines).encode("utf-8")

    print(f"[write_report] Uploading blob '{blob_name}'...")
    blob_client = container_client.get_blob_client(blob_name)
    blob_client.upload_blob(data, overwrite=True)

    blob_url = f"{account_url}/{storage_config.container_name}/{blob_name}"
    print(f"[write_report] Report uploaded to: {blob_url}")
    return blob_url