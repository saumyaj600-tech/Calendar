#!/usr/bin/env python3
"""
Demo script showing the calendar application functionality
"""

import calendar
import datetime
import json
import os
from typing import Dict, List, Optional

class CalendarApp:
    def __init__(self):
        self.reminders_file = "demo_reminders.json"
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

def demo():
    print("=== Calendar Application Demo ===\n")
    
    # Create app instance
    app = CalendarApp()
    
    # Add some sample reminders
    today = datetime.date.today()
    tomorrow = today + datetime.timedelta(days=1)
    next_week = today + datetime.timedelta(days=7)
    
    print("Adding sample reminders...")
    app.add_reminder(today.strftime("%Y-%m-%d"), "Demo: Today's task")
    app.add_reminder(tomorrow.strftime("%Y-%m-%d"), "Demo: Tomorrow's meeting")
    app.add_reminder(next_week.strftime("%Y-%m-%d"), "Demo: Weekly review")
    
    print("\nDisplaying current month calendar:")
    app.display_calendar(today.year, today.month)
    
    print(f"\nReminders for today ({today.strftime('%Y-%m-%d')}):")
    reminders = app.get_reminders_for_date(today.strftime("%Y-%m-%d"))
    for i, reminder in enumerate(reminders, 1):
        print(f"  {i}. {reminder}")
    
    print("\n=== Demo completed ===")
    print("Run 'python calendar_app.py' to use the interactive application")

if __name__ == "__main__":
    demo()