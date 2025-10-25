import json
import os
import time
from datetime import datetime
from pathlib import Path
import threading
import winsound

# Get the directory of this script
SCRIPT_DIR = Path(__file__).parent
TASKS_FILE = SCRIPT_DIR / "tasks.json"
NOTIFIED_TASKS = set()  # Track which tasks have already been notified

def load_tasks():
    """Load tasks from JSON file"""
    if not TASKS_FILE.exists():
        return []
    
    try:
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def show_notification(task_name, task_time):
    """Show Windows notification with sound"""
    try:
        # Try using win10toast for modern notifications
        from win10toast import ToastNotifier
        
        toaster = ToastNotifier()
        toaster.show_toast(
            title="⏰ Task Alert",
            msg=f"{task_name}\nTime: {task_time}",
            duration=10,
            threaded=True
        )
        
        # Play system sound
        winsound.Beep(1000, 500)  # 1000 Hz for 500ms
        time.sleep(0.2)
        winsound.Beep(1000, 500)  # Second beep
        
    except ImportError:
        # Fallback: use Windows system notification via OS
        print(f"\n{'='*50}")
        print(f"⏰ TASK ALERT!")
        print(f"Task: {task_name}")
        print(f"Time: {task_time}")
        print(f"{'='*50}\n")
        
        # Play system sound
        winsound.Beep(1000, 500)
        time.sleep(0.2)
        winsound.Beep(1000, 500)

def check_tasks():
    """Check if any task time matches current time"""
    tasks = load_tasks()
    current_time = datetime.now().strftime("%H:%M")
    
    for task in tasks:
        task_time = task.get("time")
        task_name = task.get("name")
        task_id = f"{task_name}_{task_time}"  # Unique ID
        
        if task_time and task_name:
            # Check if time matches
            if task_time == current_time:
                # Only notify if we haven't already for this task/time combination
                if task_id not in NOTIFIED_TASKS:
                    show_notification(task_name, task_time)
                    NOTIFIED_TASKS.add(task_id)
                    
                    # Remove notification ID after 1 hour (in case app restarts)
                    def reset_notification():
                        time.sleep(3600)
                        NOTIFIED_TASKS.discard(task_id)
                    
                    threading.Thread(target=reset_notification, daemon=True).start()

def main():
    """Main loop - check tasks every 10 seconds"""
    print("🔔 Task Notification Handler started...")
    print(f"📁 Watching for tasks in: {TASKS_FILE}")
    print("Press Ctrl+C to stop\n")
    
    try:
        while True:
            check_tasks()
            time.sleep(10)  # Check every 10 seconds
    except KeyboardInterrupt:
        print("\n\n🛑 Notification handler stopped.")

if __name__ == "__main__":
    main()