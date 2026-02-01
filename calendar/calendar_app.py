#!/usr/bin/env python3
"""
Monthly Calendar Application with Reminder Management
"""

import calendar
import datetime
import json
import os
from typing import Dict, List, Optional

class CalendarApp:
    def __init__(self):
        self.reminders_file = "reminders.json"
        self.reminders = self.load_reminders()
        
    def load_reminders(self) -> Dict[str, List[str]]:
        """Load reminders from JSON file"""
        if os.path.exists(self.reminders_file):
            try:
                with open(self.reminders_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {}
        return {}
    
    def save_reminders(self):
        """Save reminders to JSON file"""
        try:
            with open(self.reminders_file, 'w') as f:
                json.dump(self.reminders, f, indent=2)
        except IOError as e:
            print(f"Error saving reminders: {e}")
    
    def add_reminder(self, date: str, reminder: str):
        """Add a reminder for a specific date"""
        if date not in self.reminders:
            self.reminders[date] = []
        self.reminders[date].append(reminder)
        self.save_reminders()
        print(f"Reminder added for {date}: {reminder}")
    
    def remove_reminder(self, date: str, index: int) -> bool:
        """Remove a reminder by index for a specific date"""
        if date in self.reminders and 0 <= index < len(self.reminders[date]):
            removed = self.reminders[date].pop(index)
            if not self.reminders[date]:  # Remove date if no reminders left
                del self.reminders[date]
            self.save_reminders()
            print(f"Removed reminder: {removed}")
            return True
        return False
    
    def get_reminders_for_date(self, date: str) -> List[str]:
        """Get all reminders for a specific date"""
        return self.reminders.get(date, [])
    
    def display_calendar(self, year: int, month: int):
        """Display monthly calendar with reminders"""
        print(f"\n{calendar.month_name[month]} {year}")
        print("=" * 30)
        
        # Get calendar matrix
        cal = calendar.monthcalendar(year, month)
        
        # Print day headers
        print("Mo Tu We Th Fr Sa Su")
        
        # Print calendar with reminder indicators
        for week in cal:
            week_str = ""
            for day in week:
                if day == 0:
                    week_str += "   "
                else:
                    date_str = f"{year}-{month:02d}-{day:02d}"
                    has_reminder = date_str in self.reminders
                    day_str = f"{day:2d}"
                    if has_reminder:
                        day_str += "*"
                    else:
                        day_str += " "
                    week_str += day_str
            print(week_str)
        
        print("\n* indicates days with reminders")
        
        # Show reminders for this month
        self.show_month_reminders(year, month)
    
    def show_month_reminders(self, year: int, month: int):
        """Show all reminders for the given month"""
        month_reminders = {}
        prefix = f"{year}-{month:02d}-"
        
        for date, reminders in self.reminders.items():
            if date.startswith(prefix):
                day = int(date.split('-')[2])
                month_reminders[day] = reminders
        
        if month_reminders:
            print(f"\nReminders for {calendar.month_name[month]} {year}:")
            print("-" * 30)
            for day in sorted(month_reminders.keys()):
                date_str = f"{year}-{month:02d}-{day:02d}"
                print(f"{day:2d}: ", end="")
                for i, reminder in enumerate(month_reminders[day]):
                    print(f"  {i+1}. {reminder}")
        else:
            print(f"\nNo reminders for {calendar.month_name[month]} {year}")


def main():
    app = CalendarApp()
    today = datetime.date.today()
    current_year = today.year
    current_month = today.month
    
    while True:
        print("\n" + "="*50)
        print("MONTHLY CALENDAR WITH REMINDERS")
        print("="*50)
        print("1. Display calendar")
        print("2. Add reminder")
        print("3. Remove reminder")
        print("4. View reminders for date")
        print("5. Navigate to different month")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            app.display_calendar(current_year, current_month)
            
        elif choice == '2':
            try:
                date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
                if not date_input:
                    date_input = today.strftime("%Y-%m-%d")
                
                # Validate date format
                datetime.datetime.strptime(date_input, "%Y-%m-%d")
                
                reminder = input("Enter reminder: ").strip()
                if reminder:
                    app.add_reminder(date_input, reminder)
                else:
                    print("Reminder cannot be empty!")
            except ValueError:
                print("Invalid date format! Please use YYYY-MM-DD")
                
        elif choice == '3':
            date_input = input("Enter date (YYYY-MM-DD): ").strip()
            try:
                datetime.datetime.strptime(date_input, "%Y-%m-%d")
                reminders = app.get_reminders_for_date(date_input)
                if reminders:
                    print(f"\nReminders for {date_input}:")
                    for i, reminder in enumerate(reminders):
                        print(f"{i+1}. {reminder}")
                    
                    try:
                        index = int(input("Enter reminder number to remove: ")) - 1
                        if not app.remove_reminder(date_input, index):
                            print("Invalid reminder number!")
                    except ValueError:
                        print("Please enter a valid number!")
                else:
                    print(f"No reminders found for {date_input}")
            except ValueError:
                print("Invalid date format! Please use YYYY-MM-DD")
                
        elif choice == '4':
            date_input = input("Enter date (YYYY-MM-DD): ").strip()
            try:
                datetime.datetime.strptime(date_input, "%Y-%m-%d")
                reminders = app.get_reminders_for_date(date_input)
                if reminders:
                    print(f"\nReminders for {date_input}:")
                    for i, reminder in enumerate(reminders):
                        print(f"{i+1}. {reminder}")
                else:
                    print(f"No reminders for {date_input}")
            except ValueError:
                print("Invalid date format! Please use YYYY-MM-DD")
                
        elif choice == '5':
            try:
                year_input = input(f"Enter year (current: {current_year}): ").strip()
                month_input = input(f"Enter month 1-12 (current: {current_month}): ").strip()
                
                if year_input:
                    current_year = int(year_input)
                if month_input:
                    current_month = int(month_input)
                    if not 1 <= current_month <= 12:
                        print("Month must be between 1 and 12!")
                        current_month = today.month
                        
                print(f"Navigated to {calendar.month_name[current_month]} {current_year}")
            except ValueError:
                print("Please enter valid numbers!")
                
        elif choice == '6':
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice! Please enter 1-6.")


if __name__ == "__main__":
    main()