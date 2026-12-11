import os

#File to store tasks
File_name="tasks.txt"

#Load tasks from file
def load_tasks():
    tasks={}
    if os.path.exists(File_name):
        with open(File_name,"r") as file:
            for line in file:
                task_id, title, status = line.strip().split(" | ")
                tasks[int(task_id)]= {"title" : title, "status" : status}
    return tasks

# Save tasks to file
def save_tasks(tasks):
    with open(File_name, "w") as file:
        for task_id, task in tasks.items():
            file.write(f"{task_id} | {task['title']} | {task['status']} \n")

#Add a new task 
def add_task(tasks):
    title= input("Enter task title: ")
    task_id=max(tasks.key(), default=0) + 1
    tasks[task_id]={"title":title, "status": "incomplete"}
    print(f"Task '{title}' added.")


#View all tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        for task_id, task in tasks.items():
            print(f"[]")