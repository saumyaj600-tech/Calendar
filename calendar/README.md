# Monthly Calendar with Reminders

A simple Python console application that displays a monthly calendar and allows you to set and manage reminders for specific dates.

## Features

- **Monthly Calendar Display**: View any month/year with a clean calendar layout
- **Reminder Management**: Add, remove, and view reminders for specific dates
- **Visual Indicators**: Days with reminders are marked with an asterisk (*)
- **Persistent Storage**: Reminders are saved to a JSON file and persist between sessions
- **Navigation**: Easy navigation between different months and years
- **Date Validation**: Input validation for dates and user entries

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Clone or download the files to your local directory
2. Ensure Python 3.6+ is installed on your system

## Usage

Run the application:

```bash
python calendar_app.py
```

### Menu Options

1. **Display Calendar**: Shows the current month with reminder indicators
2. **Add Reminder**: Add a new reminder for any date
3. **Remove Reminder**: Remove existing reminders by selecting from a list
4. **View Reminders**: View all reminders for a specific date
5. **Navigate**: Change to a different month/year
6. **Exit**: Close the application

### Date Format

All dates should be entered in YYYY-MM-DD format (e.g., 2026-02-15).

### Example Usage

```
Enter date (YYYY-MM-DD) or press Enter for today: 2026-02-14
Enter reminder: Valentine's Day dinner reservation
```

## File Structure

- `calendar_app.py` - Main application file
- `reminders.json` - Automatically created file to store reminders
- `requirements.txt` - Dependencies (none required)
- `README.md` - This documentation

## Features in Detail

### Calendar Display
- Shows a traditional monthly calendar layout
- Days with reminders are marked with asterisk (*)
- Displays all reminders for the current month below the calendar

### Reminder Management
- Add multiple reminders per date
- Remove specific reminders by number
- Reminders persist between application sessions
- Automatic date validation

### Navigation
- Navigate to any month/year
- Default view shows current month
- Easy month/year input with current values as defaults

## Data Storage

Reminders are stored in `reminders.json` in the following format:
```json
{
  "2026-02-14": [
    "Valentine's Day dinner reservation",
    "Buy flowers"
  ],
  "2026-02-28": [
    "Monthly report due"
  ]
}
```

## Error Handling

The application includes robust error handling for:
- Invalid date formats
- File I/O errors
- Invalid menu selections
- Invalid reminder indices

## Future Enhancements

Potential improvements could include:
- GUI interface using tkinter
- Recurring reminders
- Reminder notifications
- Import/export functionality
- Color coding for different reminder types