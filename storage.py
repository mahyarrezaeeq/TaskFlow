import json
import datetime
import os
import shutil




def save_tasks(tasks):
    os.makedirs("backups", exist_ok=True)

    now = datetime.datetime.now()
    timestamp = now.strftime("%Y-%m-%d_%H-%M-%S")
    backup_path = os.path.join("backups", f"tasks_{timestamp}.json")

    if os.path.exists("tasks.json"):
        try:
            with open("tasks.json", "r") as file:
                json.load(file)

        except json.JSONDecodeError:
            raise RuntimeError("Cannot save: tasks.json is corrupted!")

        shutil.copy2("tasks.json", backup_path)

    with open("tasks.json", "w") as file:
        json.dump(tasks, file)




def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: tasks.json is corrupted!")        
        return []







