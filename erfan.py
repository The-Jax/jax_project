todo_list = []
while True:
    print("\n---modiriyat kar ha---")
    print("1. ezafe kardan kar")
    print("2. namayesh kar")
    print("3. hazf kar")
    print("4. exit")

    choice = input("entekhab kon:")

    if choice == "1":
        task = input("kar jadid:")
        todo_list.append(task)
        print("kar ezafe shod")
    
    elif choice == "2":
        if not todo_list:
            print("list kar ha khali hast")
        else:
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task}")
    elif choice == "3":
        if not todo_list:
            print("list kar ha khali hast")
        else:
            todo_list = todo_list.remove()
    break 
    print("khosh omadid")


