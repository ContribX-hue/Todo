# To-Do App with Notifications

## Setup Instructions

### 1. Install Python Dependencies

Open Command Prompt and run:
```bash
pip install flask win10toast
```

### 2. Start the Web Server

In Command Prompt, navigate to the Todo folder and run:
```bash
python app.py
```

Output should show:
```
🚀 Starting To-Do App Server...
🌐 Open your browser and go to: http://localhost:5000
```

**Keep this window open!**

### 3. Start the Notification Handler

Open a **new** Command Prompt window, navigate to the Todo folder, and run:
```bash
python notification_handler.py
```

Output should show:
```
🔔 Task Notification Handler started...
Press Ctrl+C to stop
```

**Keep this window open too!**

### 4. Use the App

1. Open your browser and go to: `http://localhost:5000`
2. Click "Enter" to start
3. Add tasks with a time (use HH:MM format, e.g., 14:30)
4. Tasks are automatically saved to `tasks.json`
5. When the current time matches a task time, you'll get a Windows notification with sound alerts

## How It Works

- **app.py**: Flask web server that serves the app and handles task saving
- **index.html**: Your to-do app interface (accessed via http://localhost:5000)
- **notification_handler.py**: Runs continuously in background, monitors tasks.json for time-based alerts
- **tasks.json**: Stores all your tasks in JSON format

## Important Notes

- **Both programs must be running** for full functionality (web server + notification handler)
- Tasks are saved automatically when you add or delete them
- Notifications will trigger when the current time matches the task time (exact minute)
- Each notification plays two beep sounds
- You can add multiple tasks with the same time - all will trigger notifications

## Troubleshooting

**Notifications don't appear:**
1. Make sure both `app.py` and `notification_handler.py` are running
2. Check that `tasks.json` exists and has tasks in it
3. Verify your Windows volume is not muted
4. Check if Windows notifications are enabled in your system settings

**Server won't start:**
1. Make sure port 5000 is not in use by another program
2. Try closing and reopening Command Prompt
3. Check that Flask is installed: `pip show flask`

**Web page won't load:**
1. Make sure `app.py` is running
2. Try `http://localhost:5000` in your browser
3. Check the Command Prompt for error messages