def add_task():
    pass
    task = input("Enter your task you wanna add:\n")

    if task.strip() == "":
        print("task cannot be empty")
        return

    with open("task.txt", "a") as file:
        file.write(task + "\n")

    print("Task saved")


def view_task():
    pass
    try:
        with open("task.txt", "r") as file:
            tasks = file.readlines()

        if len(tasks) == 0:
            print("No tasks found")
            return

        print("\nYour Tasks:")

        print("Total task:", len (tasks))

        for i, task in enumerate(tasks, start=1):
            print(i, task.strip())


    except FileNotFoundError:
        print("No task file found")


def delete_task():
    pass
    
    try:
        with open("task.txt", "r") as file:
            tasks = file.readlines()

        if len(tasks) == 0:
            print("No tasks found")
            return

        print("\nTasks:")
        for i, task in enumerate(tasks, start=1):
            print(i, task.strip())

        delete_index = int(input("Enter task number: ")) - 1

        if delete_index < 0 or delete_index >= len(tasks):
            print("Invalid Task Number")
            return

        tasks.pop(delete_index)

        with open("task.txt", "w") as file:
            file.writelines(tasks)

        print("Task Deleted")

    except ValueError:
        print("Invalid Task Number")

    except FileNotFoundError:
        print("Task file not found")

def search_task():
    pass
    found = False

    search = input("Enter what you want to search: ")

    try:
        with open("task.txt", "r") as file:
            tasks = file.readlines()

        print("Total tasks =", len(tasks))

        for i, task in enumerate(tasks, start=1):
            print(i, task.strip())

        print("\nSearch Results:")

        for task in tasks:
            if search.lower() in task.lower():
                print(task.strip())
                found = True

        if not found:
            print("Task not found")

    except FileNotFoundError:
        print("Task file not found")

def edit_file():
    pass
    with open("task.txt" , "r" ) as file:
        tasks = file.readlines()
    

    for x, task in enumerate(tasks , start=1):
        print(x , task.strip())


    index = int(input("enter your task:")) - 1
    new_task = input("Enter your new task:")

    if 0 <= index < len (tasks):

        tasks[index] = new_task + "\n"

    with open("task.txt" , "w") as file:
        for task in tasks:
            file.write(task)

    print("File updated")

def complete_task():
    pass
    try:
        with open("task.txt", "r") as file:
            tasks = file.readlines()

        if len(tasks) == 0:
            print("No tasks found")
            return

        for i, task in enumerate(tasks, start=1):
            print(i, task.strip())

        index = int(input("Enter completed task number: ")) - 1

        if index < 0 or index >= len(tasks):
            print("Invalid task number")
            return

        if not tasks[index].startswith("[✓]"):
            tasks[index] = "[✓] " + tasks[index]

        with open("task.txt", "w") as file:
            file.writelines(tasks)

        print("Task marked as completed")

    except ValueError:
        print("Invalid task number")

    except FileNotFoundError:
        print("Task file not found")

def clear_tasks():
    with open("task.txt", "r") as file:
        tasks = file.readlines()

    for i, task in enumerate(tasks, start=1):
        print(i, task.strip())

    index = int(input("Enter your task line number you want to clear: ")) - 1

    tasks.pop(index)

    with open("task.txt", "w") as file:
        file.writelines(tasks)

    print("Task cleared")

    
    

while True:
    print("\n===== WELCOME TO OUR TODO APP =====")

    print("\n===== TO DO LIST =====")
    print("1. Add task")
    print("2. View task")
    print("3. Delete task")
    print("4. Search task")
    print("5. Edit File")
    print("6. Complete task")
    print("7. clear task ")
    print("8. Exit")
    with open ("task.txt") as file:

        tasks = file.readlines ()
    print("Total tasks:", len(tasks))
    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_task()

    elif choice == "3":
        delete_task()

    elif choice == "4":
        search_task()

    elif choice == "5":
        edit_file()
    
    elif choice == "6":
        complete_task()

    elif choice == "7":
        clear_tasks()

    elif choice == "8":
        break

    else:
        print("Invalid choice")