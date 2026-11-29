from storage import load_tasks
from task_functions import add_task, show_tasks, edit_task, delete_task
from validators import get_integer

def main():
    tasks = load_tasks()
    while True:
        print("=====Task Manager====")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Delete Task")
        print("4. Edit Task")
        print("5. Exit")
    
        n = get_integer("Enter number 1 to 5:")
 
    
    
        if (n == 1):
            add_task(tasks)
    
        elif (n ==2):
            show_tasks(tasks)
    
        elif (n == 3):
            delete_task(tasks)  
    
    
        elif (n == 4):
            edit_task(tasks)
            
    
        elif (n == 5):
            print("Good Bye!")
            break
    
        else :
            print("Invalid number!")
    
if __name__ == "__main__":
    main()