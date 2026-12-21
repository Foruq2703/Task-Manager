import psycopg2
from dotenv import load_dotenv
import os


load_dotenv()


def connection():
    try:
        conn = psycopg2.connect(
            dbname="taskmanager_db", 
            host="localhost", 
            user="postgres", 
            password= os.getenv("PASSWORD_DB"), 
            port="5432"
        )
        return conn
    except Exception as error:
        print(f"Error in connection: {error}")
   

def create_table():
    try:
        conn = connection()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE if not exists Task(
                id serial primary key,
                title varchar(100),
                caption text,
                created_at timestamp default now(),
                status boolean default false 
            );
                    """)
    except Exception as error:
        print(f"Error in creaate table {error}")
    finally:
        conn.commit()
        cur.close()
        conn.close()




def create_task(title, caption):
    try:
        conn = connection()
        cur = conn.cursor()
        cur.execute("""
        INSERT INTO task (title, caption) Values
        (%s, %s)
        """, (title, caption))
        return True
    except Exception as error:
        print(f"Error in create task {error}")
        return False
    finally:
        conn.commit()
        cur.close()
        conn.close()


def show_task():
    try:
        conn = connection()
        cur = conn.cursor()
        cur.execute("""
        select * from task
        """, )
        tasks = cur.fetchall()
        return tasks
    except Exception as error:
        print(f"Error in create task {error}")
        return False
    finally:
        conn.commit()
        cur.close()
        conn.close() 


def search_task(task_id):
    try:
        conn = connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT * FROM task
            WHERE id = %s
        """, (task_id,))

        task = cur.fetchone()
        return task

    except Exception as error:
        print(f"Error in search task: {error}")
        return False

    finally:
        cur.close()
        conn.close()

def update_task(task_id, title, caption):
    conn = connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE task SET title = %s, caption = %s WHERE id = %s",
        (title, caption, task_id)
    )

    conn.commit()
    cur.close()
    conn.close()


def delete_task(task_id):
    try:
        conn = connection()
        cur = conn.cursor()

        cur.execute("""
            DELETE FROM task
            WHERE id = %s
        """, (task_id,))

        conn.commit()
        return cur.rowcount > 0

    except Exception as error:
        print(f"Error in delete task: {error}")
        return False

    finally:
        cur.close()
        conn.close()