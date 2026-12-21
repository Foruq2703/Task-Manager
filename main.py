# import asyncio
# import time

# async def task(name):
#     print(f"work start {name}")
#     await asyncio.sleep(2)
#     print(f"work done {name}")

# async def main():
#     await asyncio.gather(
#         task("Foruq"),
#         task("Muhammad"),
#         task("Adib")
#     )

# asyncio.run(main())




from connection import create_table, create_task, show_task, search_task, update_task, delete_task

while True:
    create_table()

    n = int(input("===Menu===\n1)Create task\n2)View Task\n3)Search Task\n4)Update Task\n5)Delete Task\n0)Exit\nChoose one: "))
    match n:
        case 1:
            print("Create task!")
            title = input("Enter title your task: ")
            caption = input("Enter caption your task: ")

            status = create_task(title, caption)

            if status == True:
                print("Create task successfully")
            else:
                print("Error in create")

        case 2:
            print("Your tasks!")
            tasks = show_task()

            if tasks:
                for task in tasks:
                    print(f"""
Task id: {task[0]}
Task title: {task[1]}
Task caption: {task[2]}
Task created at: {task[3]}
Task status: {task[4]}
""")
            else:
                print("No tasks found")

        case 3:
            print("Search Task!")
            task_id = int(input("Enter task ID: "))

            task = search_task(task_id)

            if task:
                print(f"""
Task id: {task[0]}
Task title: {task[1]}
Task caption: {task[2]}
Task created at: {task[3]}
Task status: {task[4]}
""")
            else:
                print("Task not found")

        case 4:
            print("Update Task!")
            task_id = int(input("Enter task ID: "))

            task = search_task(task_id)

            if task:
                title = input("Enter new title: ")
                caption = input("Enter new caption: ")

                update_task(task_id, title, caption)
                print("Task updated successfully")
            else:
                print("Task not found")

        case 5:
            print("Delete Task!")
            task_id = int(input("Enter task ID: "))

            status = delete_task(task_id)

            if status:
                print("Task deleted successfully")
            else:
                print("Task not found")
        
        case 0:
            print("Exit")
            break

        case _:
            print("Error in choose operation")