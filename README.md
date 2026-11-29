# TaskFlow 📝

A simple, modular command-line task manager built with Python.

TaskFlow helps you organize your daily tasks, track their duration and priority, and manage their completion status — all from your terminal.

## ✨ Features

- **Add Tasks:** Create tasks with a title, duration, priority, and completion status.
- **View Tasks:** Display your saved tasks.
- **Edit Tasks:** Update existing task information.
- **Delete Tasks:** Remove tasks when they are no longer needed.
- **Data Persistence:** Store tasks in JSON format.
- **Automatic Backups:** Create timestamped backups before updating existing data.
- **Input Validation:** Handle invalid user inputs.
- **Error Handling:** Detect missing or corrupted JSON files.
- **Modular Structure:** Keep application logic, storage, and validation separate.

## 🛠️ Built With

- Python 3
- JSON
- Git & GitHub

## 📁 Project Structure

```text
TaskFlow/
├── main.py
├── task_functions.py
├── storage.py
├── validators.py
├── tasks.json
├── backups/
└── .gitignore
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone git@github.com:mahyarrezaeeq/TaskFlow.git
```

### 2. Navigate to the project directory

```bash
cd TaskFlow
```

### 3. Run the application

```bash
python3 main.py
```

## 📋 Task Information

Each task contains the following fields:

| Field | Description |
|---|---|
| Title | Task name |
| Duration | Estimated duration in minutes |
| Priority | Low, Medium, or High |
| Completed | Completion status (True/False) |

## 💾 Data Storage & Backups

TaskFlow uses JSON to persist task data between application sessions.

Before overwriting an existing valid `tasks.json` file, the application creates a timestamped backup inside the `backups/` directory.

## 🎯 Project Goals

This project was built as a hands-on Python learning project, focusing on:

- Functions and modular programming
- File handling and JSON serialization
- Exception handling and input validation
- Working with Git and GitHub
- Basic software organization and maintainability

## 🔮 Future Improvements

- Restore tasks from backups
- Add automated unit tests
- Improve the command-line interface
- Add task filtering and sorting

## 📄 License

This project is currently shared without a specified open-source license.

---

**Built with Python and curiosity.** 🚀
