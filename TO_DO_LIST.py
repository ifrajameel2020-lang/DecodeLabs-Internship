
my_tasks = []

while True:
    print("\n--- TO-DO PROGRAM ---")
    print("1. Add a new task")
    print("2. View current tasks")
    print("3. Exit the program")
    
    user_choice = input("Select an option (1, 2, or 3): ").strip()
    
    if user_choice == "1":
        # Handle adding task
        new_task = input("What task do you want to add? ").strip()
        if new_task != "":
            my_tasks.append(new_task)
            print("Successfully added to your list!")
        else:
            print("Error: You cannot add an empty task.")
            
    elif user_choice == "2":
        # Handle printing task loops
        print("\n--- YOUR TASK LIST ---")
        if len(my_tasks) == 0:
            print("Your list is currently empty.")
        else:
            counter = 1
            for task in my_tasks:
                print(f"{counter}. {task}")
                counter += 1
                
    elif user_choice == "3":
        # Handle exiting
        print("Closing backend application. Goodbye!")
        break
        
    else:
        # Handle input errors
        print("Invalid choice! Please select 1, 2, or 3.")
        