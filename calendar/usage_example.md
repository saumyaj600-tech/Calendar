# Calendar Application Usage Example

## Running the Application

```bash
python calendar_app.py
```

## Sample Session

```
==================================================
MONTHLY CALENDAR WITH REMINDERS
==================================================
1. Display calendar
2. Add reminder
3. Remove reminder
4. View reminders for date
5. Navigate to different month
6. Exit

Enter your choice (1-6): 1

February 2026
==============================
Mo Tu We Th Fr Sa Su
                1  2 
 3  4  5  6  7  8  9 
10 11 12 13 14 15 16 
17 18 19 20 21 22 23 
24 25 26 27 28       

* indicates days with reminders

No reminders for February 2026

Enter your choice (1-6): 2
Enter date (YYYY-MM-DD) or press Enter for today: 2026-02-14
Enter reminder: Valentine's Day dinner reservation
Reminder added for 2026-02-14: Valentine's Day dinner reservation

Enter your choice (1-6): 1

February 2026
==============================
Mo Tu We Th Fr Sa Su
                1  2 
 3  4  5  6  7  8  9 
10 11 12 13 14* 15 16 
17 18 19 20 21 22 23 
24 25 26 27 28       

* indicates days with reminders

Reminders for February 2026:
------------------------------
14:   1. Valentine's Day dinner reservation
```

## Key Features Demonstrated

1. **Calendar Display**: Shows current month with visual indicators for reminder days
2. **Add Reminders**: Easy date input with validation
3. **Visual Indicators**: Days with reminders marked with asterisk (*)
4. **Persistent Storage**: Reminders saved automatically to JSON file
5. **Month Navigation**: Can view any month/year
6. **Reminder Management**: Add, view, and remove reminders

## File Structure After Use

- `calendar_app.py` - Main application
- `reminders.json` - Automatically created to store your reminders
- `README.md` - Documentation
- `requirements.txt` - Dependencies (none required)