
tasks=[]
def display_menu():
    print("\nTo-Do List ")
    print("1. ADD TASK")
    print("2. EDIT TASK")
    print("3. DELETE TASK")
    print("4. EXIT")

    while True:
        display_menu()

        choice=input("Enter your choice:")

        if choice=="1":
            task=input("Enter the task to add:")
            tasks.append(task)
            print("Task added successfully!!")

        elif choice=="2":
            if tasks:
                for index,task in enumerate(tasks):
                    print(f"{index+1}.{task}")

            try:
                task_index=int(input("ENter the task number to edit:"))
                if 1<=task_index<=len(tasks):
                    new_task=input("enter new task:")
                    tasks[task_index]=new_task
                    print("Task edited successfully!!")
                else:
                    print("invalid index")
            except ValueError:
                print("Please enter a valid number")
            else: print("No tasks to edit!!")


        elif choice=="3":
            if tasks:
                for index,task in enumerate(tasks):
                    print(f"{index+1}.{task}")
            try:
                task_index=int(input("Enter the task number to delete:"))-1
                if 0<=task_index<len(tasks):
                    deleted_task=tasks.pop(task_index)
                    print(f"Task '{deleted_task}' deleted successfully!!!")
                else:print("Invalid index")

            except ValueError:
                print("please enter a valid number")
            else:print("No tasks to delete")

        elif choice=='4':
            print("BYE BYE")
            break

        else:
            print("invalid choice")
        
