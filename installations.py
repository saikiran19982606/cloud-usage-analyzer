# installations.py
"""
Simple dependency check for demo purposes.
"""

def check_dependencies() -> None:
    try:
        import azure.storage.blob  # type: ignore  # noqa: F401
        print("[installations] 'azure-storage-blob' is installed in this environment.")
    except ImportError:
        print(
            "[installations] 'azure-storage-blob' is NOT installed. "
            "Run 'pip install -r requirements.txt' in your activated venv."
        )