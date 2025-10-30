class TodoList:
    def __init__(self):
        self.tasks = []
        
    def add_task(self, task):
        """Add a new task to the list"""
        self.tasks.append({"task": task, "completed": False})
        print(f"Task '{task}' added successfully!")
        
    def remove_task(self, index):
        """Remove a task by its index"""
        if 0 <= index < len(self.tasks):
            removed_task = self.tasks.pop(index)
            print(f"Task '{removed_task['task']}' removed successfully!")
        else:
            print("Invalid task index!")
            
    def view_tasks(self):
        """Display all tasks"""
        if not self.tasks:
            print("\nYour to-do list is empty!")
            return
            
        print("\nYour To-Do List:")
        print("----------------")
        for i, task in enumerate(self.tasks):
            status = "✓" if task["completed"] else " "
            print(f"{i}. [{status}] {task['task']}")
            
    def mark_completed(self, index):
        """Mark a task as completed"""
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            print(f"Task '{self.tasks[index]['task']}' marked as completed!")
        else:
            print("Invalid task index!")

def print_menu():
    """Display the menu options"""
    print("\nTo-Do List Menu:")
    print("1. Add Task")
    print("2. Remove Task")
    print("3. View Tasks")
    print("4. Mark Task as Completed")
    print("5. Exit")

def main():
    todo_list = TodoList()
    
    while True:
        print_menu()
        try:
            choice = input("\nEnter your choice (1-5): ")
            
            if choice == '1':
                task = input("Enter the task: ")
                todo_list.add_task(task)
                
            elif choice == '2':
                todo_list.view_tasks()
                if todo_list.tasks:
                    index = int(input("Enter the task number to remove: "))
                    todo_list.remove_task(index)
                    
            elif choice == '3':
                todo_list.view_tasks()
                
            elif choice == '4':
                todo_list.view_tasks()
                if todo_list.tasks:
                    index = int(input("Enter the task number to mark as completed: "))
                    todo_list.mark_completed(index)
                    
            elif choice == '5':
                print("Thank you for using the To-Do List app!")
                break
                
            else:
                print("Invalid choice! Please select 1-5.")
                
        except ValueError:
            print("Invalid input! Please enter a number.")
        except Exception as e:
            print(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()