import json
import os
from datetime import datetime
from typing import List, Dict

DATA_FILE = "tasks.json"

class TaskManager:
    #class to manage CRUD operations.
    def __init__(self):
        self.tasks = self._load_data()

    def _load_data(self) -> List[Dict]:
        if not os.path.exists(DATA_FILE):
            return []
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            return []

    def _save_data(self):
        try:
            with open(DATA_FILE, "w") as file:
                json.dump(self.tasks, file, indent=4)
        except IOError as e:
            print(f"Error saving data: {e}")

    def add_task(self, description: str):
        new_task = {
            "description": description,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        self.tasks.append(new_task)
        self._save_data()

    def toggle_complete(self, index: int) -> bool:

        if 0 <= index < len(self.tasks):
            # Flip the boolean (True -> False, False -> True)
            current_status = self.tasks[index]["completed"]
            self.tasks[index]["completed"] = not current_status
            self._save_data()
            return True
        return False

    def delete_task(self, index: int) -> bool:
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            self._save_data()
            return True
        return False

    def get_all_tasks(self) -> List[Dict]:
        return self.tasks