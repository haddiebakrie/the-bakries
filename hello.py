todos = []

running = True

print("Select one of the following commands \n1. Show all Todos \n2. Delete all Todos \nq. Quit Program")

while running:
    
    item = input("(q to Quit) Enter a new Todo item: ")
    
    if item.lower() == "q":
        running = False
    
    elif item == "1":
        lenght_of_todos = len(todos)
        
        print(f"You currently have {lenght_of_todos} items in your list." + "These are your todo items")
        
        print(todos)
        
    elif item == "2":
        todos.clear()
        print("Todo list has been cleared")

    else:
        todos.append(item)
        print(item + " has been added to your todos")
    
    
print("Program ended")