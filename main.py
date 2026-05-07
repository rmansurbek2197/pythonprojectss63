class DailyPlanner:
    def __init__(self):
        self.tasks = []

    def add_task(self, task_name, task_time):
        self.tasks.append((task_name, task_time))

    def delete_task(self, task_name):
        for task in self.tasks:
            if task[0] == task_name:
                self.tasks.remove(task)
                break

    def view_tasks(self):
        for task in self.tasks:
            print(f"Task: {task[0]}, Time: {task[1]}")

    def save_tasks(self, filename):
        with open(filename, 'w') as file:
            for task in self.tasks:
                file.write(f"{task[0]},{task[1]}\n")

    def load_tasks(self, filename):
        try:
            with open(filename, 'r') as file:
                for line in file:
                    task_name, task_time = line.strip().split(',')
                    self.tasks.append((task_name, task_time))
        except FileNotFoundError:
            pass

def main():
    planner = DailyPlanner()
    while True:
        print("1. Add task")
        print("2. Delete task")
        print("3. View tasks")
        print("4. Save tasks")
        print("5. Load tasks")
        print("6. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            task_name = input("Enter task name: ")
            task_time = input("Enter task time: ")
            planner.add_task(task_name, task_time)
        elif choice == "2":
            task_name = input("Enter task name: ")
            planner.delete_task(task_name)
        elif choice == "3":
            planner.view_tasks()
        elif choice == "4":
            filename = input("Enter filename: ")
            planner.save_tasks(filename)
        elif choice == "5":
            filename = input("Enter filename: ")
            planner.load_tasks(filename)
        elif choice == "6":
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()