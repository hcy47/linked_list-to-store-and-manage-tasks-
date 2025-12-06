

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def get(self, index):
        curr = self.head
        count = 0
        while curr:
            if count == index:
                return curr
            curr = curr.next
            count += 1
        return None

    def remove(self, index):
        if not self.head:
            return False

        if index == 0:
            self.head = self.head.next
            return True

        prev = self.get(index - 1)
        if prev and prev.next:
            prev.next = prev.next.next
            return True

        return False

    def size(self):
        count = 0
        curr = self.head
        while curr:
            curr = curr.next
            count += 1
        return count


  #  TASK CLASS

class Task:
    def __init__(self, name, status="incomplete"):
        self.name = name
        self.status = status

    def __str__(self):
        return f"{self.name} - {self.status}"



#  TO-DO LIST MANAGER

class ToDoList:
    def __init__(self, title="My To-Do List"):
        self.title = title
        self.tasks = LinkedList()

    def add_task(self, name):
        self.tasks.insert_end(Task(name))
        print("Task added!")

    def complete_task(self, position):
        index = position - 1
        node = self.tasks.get(index)
        if node:
            node.data.status = "complete"
            print("Task marked complete!")
        else:
            print("Invalid task number.")

    def remove_task(self, position):
        index = position - 1
        if self.tasks.remove(index):
            print("Task removed!")
        else:
            print("Invalid task number.")

    def view_tasks(self):
        print(f"\n{self.title} ")
        curr = self.tasks.head
        i = 1
        if not curr:
            print("No tasks yet.")
        while curr:
            print(f"{i}. {curr.data}")
            curr = curr.next
            i += 1
        print("\n")





def menu():
    todo = ToDoList("To-Do List Manager")
    
    while True:
        print("Choose an option:")
        print("1. Add Task")
        print("2. Complete Task")
        print("3. Remove Task")
        print("4. View All Tasks")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter task description: ")
            todo.add_task(name)

        elif choice == "2":
            num = int(input("Enter task number to complete: "))
            todo.complete_task(num)

        elif choice == "3":
            num = int(input("Enter task number to remove: "))
            todo.remove_task(num)

        elif choice == "4":
            todo.view_tasks()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.\n")
            

if __name__ == "__main__":
    menu()