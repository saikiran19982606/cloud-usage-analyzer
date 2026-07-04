# accesskeys.py
"""
Azure Storage configuration.
Reads from environment variables:
- AZURE_STORAGE_ACCOUNT_NAME
- AZURE_STORAGE_ACCOUNT_KEY
- AZURE_STORAGE_CONTAINER
"""

from dataclasses import dataclass
import os


@dataclass
class AzureStorageConfig:
    account_name: str
    account_key: str
    container_name: str


def get_storage_config() -> AzureStorageConfig:
    account_name = os.environ.get("AZURE_STORAGE_ACCOUNT_NAME")
    account_key = os.environ.get("AZURE_STORAGE_ACCOUNT_KEY")
    container_name = os.environ.get("AZURE_STORAGE_CONTAINER", "usage-reports")

    if not account_name or not account_key:
        raise RuntimeError(
            "AZURE_STORAGE_ACCOUNT_NAME or AZURE_STORAGE_ACCOUNT_KEY not set in environment."
        )

    print(
        f"[accesskeys] Using storage account '{account_name}', "
        f"container '{container_name}'"
    )
    return AzureStorageConfig(
        account_name=account_name,
        account_key=account_key,
        container_name=container_name,
    )