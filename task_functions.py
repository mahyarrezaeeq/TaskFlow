from storage import save_tasks
from validators import get_integer

def add_task(tasks):
        
        task = input("Enter Task Title:")
        
        while True:
            duration = get_integer("Please Enter Duration:")
            if(duration > 0):
                break
            else:
                print("Duration must be greater then zero!")
                 


        
        
        priority = input("Enter Task Priority:").lower()
        while priority != "low" and priority != "medium" and priority != "high":
            print("The priority should be low,medium or high!")
            priority = input("Enter Task Priority:").lower()
        


        completed = input("Enter yes/no:").lower()
        while (completed != "yes" and completed != "no"):
                completed = input("Enter yes/no:").lower()
        completed = completed == "yes"
        
        
        
        new_task = {
            "title": task,
            "duration": duration,
            "priority": priority,
            "completed": completed,
        }
        tasks.append(new_task)
        save_tasks(tasks)
        


def show_tasks(tasks):
        print("====Your Tasks:====")
        print()
        for task in tasks:
            print(f"Task: {task['title']}")
            print(f"Duration: {task['duration']}")
            print(f"Priority: {task['priority']}")
            print(f"Completed: {task['completed']}")
            print()



def delete_task(tasks):
    if(0 < len(tasks)):
        counter = 0
        for task in tasks:
            print(f"{counter}-Task:{task['title']}")
            counter += 1
        while True:
            delete_index = get_integer("Please Enter the Task number that you want to delete(0 to n):")
            if(0 <= delete_index < len(tasks)):
                    tasks.pop(delete_index)
                    print("Your Task successfully deleted!")
                    save_tasks(tasks)
                    break
            else:
                print("Invalid Task number!")
    else:
        print("The Task list is empty!")
        


def edit_task(tasks):

    if len(tasks) == 0:
        print("Your Task list is empty!")
        return

    counter = 0
    for task in tasks:
        print(f"{counter}-Task:{task['title']}")
        counter += 1

    # Get task index
    while True:
        edit_index = get_integer("Please Enter the task number that you want to edit:")

        if 0 <= edit_index < len(tasks):
            break
        else:
            print("Invalid Task number!")

    # Edit menu
    print("1. Edit title")
    print("2. Edit Duration")
    print("3. Edit Priority")
    print("4. Edit Completed")

    while True:
            ed_in = get_integer("What do you want to do:")
           
            if ed_in in [1, 2, 3, 4]:
                break
            else:
                print("Invalid Number!")

    # Edit operations
    if ed_in == 1:
        new_title = input("Enter new Task title:")
        tasks[edit_index]["title"] = new_title
        print("Your Task Title Updated!")

    elif ed_in == 2:
        while True:
            new_duration = get_integer("Enter new Task duration:")

            if new_duration > 0:
                break
            else:
                print("Duration must be greater than zero!")

        tasks[edit_index]["duration"] = new_duration
        print("Your Task Duration Updated!")

    elif ed_in == 3:
        new_priority = input("Enter new Task priority:").lower()

        while new_priority not in ["low", "medium", "high"]:
            print("Priority should be low, medium or high!")
            new_priority = input("Enter new Task priority:").lower()

        tasks[edit_index]["priority"] = new_priority
        print("Your Task Priority Updated!")

    elif ed_in == 4:
        new_completed = input("Enter new Task Completed Status:").lower()

        while new_completed not in ["yes", "no"]:
            print("Please enter yes or no!")
            new_completed = input("Enter new Task Completed Status:").lower()

        new_completed = new_completed == "yes"
        tasks[edit_index]["completed"] = new_completed
        print("Your Task Completed Status Updated!")

    save_tasks(tasks)
