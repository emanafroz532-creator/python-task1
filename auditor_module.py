import os
import math
from datetime import datetime, timedelta


def scan_directory(folder_path):

    files_data = []

    for item in os.listdir(folder_path):

        full_path = os.path.join(folder_path, item)

        if os.path.isfile(full_path):

            stat_info = os.stat(full_path)

            size_bytes = stat_info.st_size
            size_kb = math.ceil(size_bytes / 1024)

            modified_time = datetime.fromtimestamp(stat_info.st_mtime)

            file_type = item.split(".")[-1] if "." in item else "unknown"

            files_data.append({
                "name": item,
                "size_kb": size_kb,
                "type": file_type,
                "modified": modified_time
            })

    return files_data



def check_old_files(files_data):

    flagged = []

    limit_date = datetime.now() - timedelta(days=30)

    for file in files_data:

        if file["modified"] < limit_date:
            flagged.append(file)

    return flagged



def calculate_penalties(flagged_files):

    penalties = []

    for file in flagged_files:

        days_old = (datetime.now() - file["modified"]).days

        fine = math.floor(days_old * 0.5)

        penalties.append({
            "name": file["name"],
            "days_old": days_old,
            "fine": fine
        })

    return penalties