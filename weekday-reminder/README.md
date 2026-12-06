# Weekday Reminder

Keep a list of things you think of on the weekend that need business hours.  Every Monday at 10:00 AM a big red box pops up with the list.

## Setup (needs Python 3)

1. Copy `weekday_reminder.py` somewhere on your computer.
2. Make it start automatically when you log in:
   - **Windows:** press Win+R, type `shell:startup`, and in that folder create a shortcut with target:
     `pythonw "C:\path\to\weekday_reminder.py" watch`
   - **Mac:** System Settings > General > Login Items, or run `python3 weekday_reminder.py watch &` from Terminal.

## Using it

- `python weekday_reminder.py` - opens the list window (type, press Enter to add, select + Remove when done).
- `python weekday_reminder.py add "Call the DMV"` - add from the command line.
- `python weekday_reminder.py popup` - preview the red popup.

If your computer is off at 10 AM Monday, the popup appears as soon as it is on later that Monday.  Close it with the X in the top right (or Esc).
