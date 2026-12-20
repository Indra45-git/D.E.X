import sys
from pathlib import Path


class TeeStream:
    """Duplicates stream writes to both the standard terminal and logs.txt."""

    def __init__(self, original_stream, file_path: Path):
        self.original_stream = original_stream
        self.file_path = str(file_path)

    def write(self, message: str) -> None:
        try:
            self.original_stream.write(message)
            self.original_stream.flush()
        except Exception:
            pass

        try:
            with open(self.file_path, "a", encoding="utf-8", errors="replace") as f:
                f.write(message)
        except Exception:
            pass

    def flush(self) -> None:
        try:
            self.original_stream.flush()
        except Exception:
            pass

    def isatty(self) -> bool:
        return getattr(self.original_stream, "isatty", lambda: False)()

    def fileno(self):
        return getattr(self.original_stream, "fileno", lambda: None)()


def setup_file_logging(reset: bool = False) -> None:
    """
    Ensures sys.stdout and sys.stderr are duplicated to logs.txt.
    If reset=True, truncates logs.txt to start fresh for a new session.
    """
    from config import LOG_FILE

    if reset:
        try:
            with open(LOG_FILE, "w", encoding="utf-8") as f:
                f.write("")
        except Exception as e:
            try:
                print(f"[WARN] Could not reset log file {LOG_FILE}: {e}")
            except Exception:
                pass

    if not isinstance(sys.stdout, TeeStream):
        sys.stdout = TeeStream(sys.stdout, LOG_FILE)

    if not isinstance(sys.stderr, TeeStream):
        sys.stderr = TeeStream(sys.stderr, LOG_FILE)

