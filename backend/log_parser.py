# backend/log_parser.py

def read_logs(file_path):
    with open(file_path, "r") as file:
        logs = file.readlines()

    return [log.strip() for log in logs]