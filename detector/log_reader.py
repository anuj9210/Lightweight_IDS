# detector/log_reader.py
import time
import os

def follow(logfile_path):
    """Continuously yield new lines appended to the log file."""
    with open(logfile_path, "r") as file:
        file.seek(0, os.SEEK_END)  # Move to end of file to get only new lines
        while True:
            line = file.readline()
            if not line:
                time.sleep(0.5)
                continue
            yield line

def read_logs(log_path):
    """Generator to stream new log lines from a file."""
    for line in follow(log_path):
        yield line


