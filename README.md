class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

    def mark_done(self):
        self.done = True


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        self.tasks.append(Task(title))

    def list_tasks(self):
        return self.tasks

    def get_task(self, index):
        if 0 <= index < len(self.tasks):
            return self.tasks[index]
        return None

    def mark_task_done(self, index):
        task = self.get_task(index)
        if task:
            task.mark_done()
        else:
            print("Task not found")


manager = TaskManager()

while True:
    print("\n1. Add task")
    print("2. List tasks")
    print("3. Quit")
    print("4. Mark task done")
    choice = input("Choose: ")

    if choice == "1":
        title = input("Title: ")
        manager.add_task(title)

    elif choice == "2":
        number = 1
        for task in manager.list_tasks():
            if task.done:
                print(number, task.title, "- Done")
            else:
                print(number, task.title, "- Not done")
            number += 1

    elif choice == "3":
        break

    elif choice == "4":
        number = int(input("Task number: "))
        manager.mark_task_done(number - 1)

    else:
        print("Invalid choice")
