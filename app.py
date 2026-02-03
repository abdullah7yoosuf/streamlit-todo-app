import streamlit as st
import json
import os

DATA_FILE = "todo_data.json"

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

st.set_page_config(page_title="To-Do App", layout="centered")

st.title("✅ Hybrid To-Do List App")

tasks = load_tasks()

new_task = st.text_input("Add a new task")

if st.button("Add Task"):
    if new_task.strip():
        tasks.append({"task": new_task, "done": False})
        save_tasks(tasks)
        st.rerun()

st.subheader("Your Tasks")

for i, task in enumerate(tasks):
    col1, col2 = st.columns([0.8, 0.2])

    with col1:
        checked = st.checkbox(task["task"], task["done"], key=i)
        tasks[i]["done"] = checked

    with col2:
        if st.button("❌", key=f"del{i}"):
            tasks.pop(i)
            save_tasks(tasks)
            st.rerun()

save_tasks(tasks)
