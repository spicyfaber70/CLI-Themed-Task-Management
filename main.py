import os
from task_manager import TaskManager

# ANSI color codes for terminal formatting
COLOR_RESET = "\033[0m"
COLOR_GREEN = "\033[92m"
COLOR_RED = "\033[91m"
COLOR_CYAN = "\033[96m"
COLOR_YELLOW = "\033[93m"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print(f"{COLOR_CYAN}========================================{COLOR_RESET}")
    print(f"{COLOR_CYAN}        TASK MANAGER v2.0            {COLOR_RESET}")
    print(f"{COLOR_CYAN}========================================{COLOR_RESET}")

def display_list(manager):
    tasks = manager.get_all_tasks()
    print(f"\n{COLOR_YELLOW}YOUR TASKS:{COLOR_RESET}")
    
    if not tasks:
        print("  (No tasks found. Add one to get started!)")
        return

    print(f"{'ID':<4} {'Status':<10} {'Description':<30} {'Created'}")
    print("-" * 60)

    for index, task in enumerate(tasks):
        if task['completed']:
            status_icon = f"{COLOR_GREEN}[DONE]{COLOR_RESET}"
            desc_text = f"{COLOR_GREEN}{task['description']}{COLOR_RESET}"
        else:
            status_icon = f"{COLOR_RED}[TODO]{COLOR_RESET}"
            desc_text = task['description']

        print(f"{index + 1:<4} {status_icon:<19} {desc_text:<40} {task['created_at']}")
    print("-" * 60)

def get_valid_index(prompt, max_index):
    while True:
        try:
            choice = input(prompt)
            value = int(choice)
            if 1 <= value <= max_index:
                return value - 1
            else:
                print(f"{COLOR_RED}Error: Please enter a number between 1 and {max_index}{COLOR_RESET}")
        except ValueError:
            print(f"{COLOR_RED}Error: That is not a valid number.{COLOR_RESET}")

def main():
    manager = TaskManager()

    while True:
        clear_screen()
        print_header()
        display_list(manager)

        print("\nOPTIONS:")
        print("1. Add Task")
        print("2. Toggle Complete")
        print("3. Delete Task")
        print("4. Exit")

        user_input = input("\nSelect an option (1-4): ")

        if user_input == "1":
            desc = input("Enter task description: ")
            if desc.strip():
                manager.add_task(desc)
            
        elif user_input == "2":
            tasks = manager.get_all_tasks()
            if tasks:
                index = get_valid_index("Number to toggle: ", len(tasks))
                manager.toggle_complete(index)
            else:
                input("No tasks to complete. Press Enter...")

        elif user_input == "3":
            tasks = manager.get_all_tasks()
            if tasks:
                index = get_valid_index("Number to delete: ", len(tasks))
                manager.delete_task(index)
            else:
                input("No tasks to delete. Press Enter...")

        elif user_input == "4":
            print("Goodbye!")
            break
        
        else:
            input("Invalid option. Press Enter to continue...")

if __name__ == "__main__":
    main()