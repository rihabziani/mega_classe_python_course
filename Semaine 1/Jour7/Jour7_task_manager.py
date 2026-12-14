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
    task_id=max(tasks.keys(), default=0) + 1
    tasks[task_id]={"title":title, "status": "incomplete"}
    print(f"Task '{title}' added.")


#View all tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        for task_id, task in tasks.items():
            print(f"[{task_id}] {task['title']} - {task['status']}")
        print("I want to understand the structure of tasks")
        print(tasks)

# Mark tas as complete
def mark_task_complete(tasks):
    tasks_id=int(input("Enter task ID to mark complete: "))
    if tasks_id in tasks:
        tasks[tasks_id]["status"]="complete"
        print(f"Task '{tasks[tasks_id]['title']}' marked as complete.")
    else:
        print("Task ID not found.")

#Delete a task
def delete_task(tasks):
    tasks_id=int(input("Enter task ID to delete: "))
    if tasks_id in tasks:
        deleted_task= tasks.pop(tasks_id)
        print(f"Task '{deleted_task['title']}' deleted.")
    else:
        print("Task ID not found.")

#Main menu
def main():
    tasks= load_tasks()
    while True:
        print("\nTask Manager Menu:")
        print("1. Add Task")
        print("2. View tasks")
        print("3. Mark task as completed")
        print("4. Delete a task")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice=="1":
            add_task(tasks)
        elif choice=="2":
            view_tasks(tasks)
        elif choice=="3":
            mark_task_complete(tasks)
        elif choice=="4":
            delete_task(tasks)
        elif choice=="5":
            save_tasks(tasks) #Pour sauvegarder les taches dans le fichier .txt avant de quitter 
            print("Goodbye")
            break
        else:
            print("Invalide Choice. Please try again")

#Exécuter la fonction principale en python
if __name__=="__main__":
    main()