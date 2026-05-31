from dataclasses import dataclass
from typing import List, Dict, Optional
import random

@dataclass
class Course:
    code: str
    name: str
    teacher: str
    hours_per_week: int
    semester: int

@dataclass
class Room:
    name: str
    capacity: int

@dataclass
class TimeSlot:
    day: str
    period: int  # 1 to 8 (e.g., 8 AM to 4 PM)

class Timetable:
    def __init__(self):
        self.schedule: Dict[TimeSlot, Dict[str, str]] = {}  # {TimeSlot: {Room: Course}}
        self.teacher_schedule: Dict[str, List[TimeSlot]] = {}
        self.days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        self.periods = list(range(1, 7))  # 6 periods per day

    def is_available(self, teacher: str, room: str, timeslot: TimeSlot) -> bool:
        # Check teacher availability
        if teacher in self.teacher_schedule:
            if timeslot in self.teacher_schedule[teacher]:
                return False
        
        # Check room availability
        if timeslot in self.schedule:
            if room in self.schedule[timeslot]:
                return False
        return True

    def assign(self, course: Course, room: Room, timeslot: TimeSlot):
        if timeslot not in self.schedule:
            self.schedule[timeslot] = {}
        
        self.schedule[timeslot][room.name] = course.code
        
        if course.teacher not in self.teacher_schedule:
            self.teacher_schedule[course.teacher] = []
        self.teacher_schedule[course.teacher].append(timeslot)

    def generate(self, courses: List[Course], rooms: List[Room]) -> bool:
        # Sort courses by hours (most constrained first)
        courses = sorted(courses, key=lambda x: x.hours_per_week, reverse=True)
        
        for course in courses:
            assigned = False
            attempts = 0
            
            while not assigned and attempts < 100:  # Prevent infinite loop
                attempts += 1
                day = random.choice(self.days)
                period = random.choice(self.periods)
                timeslot = TimeSlot(day, period)
                room = random.choice(rooms)
                
                if self.is_available(course.teacher, room.name, timeslot):
                    self.assign(course, room, timeslot)
                    assigned = True
            
            if not assigned:
                print(f"⚠️ Could not schedule: {course.code}")
                return False
        return True

    def display(self):
        print("\n" + "="*80)
        print("🏛️  UNIVERSITY TIMETABLE")
        print("="*80)
        
        for day in self.days:
            print(f"\n📅 {day}")
            print("-" * 60)
            for period in self.periods:
                timeslot = TimeSlot(day, period)
                if timeslot in self.schedule:
                    for room, course_code in self.schedule[timeslot].items():
                        print(f"Period {period:2d} | Room: {room:8} | Course: {course_code}")
                else:
                    print(f"Period {period:2d} | Free")


# ====================== SAMPLE DATA ======================

courses = [
    Course("CS101", "Introduction to Programming", "Dr. Smith", 4, 1),
    Course("CS102", "Data Structures", "Prof. Johnson", 4, 1),
    Course("CS201", "Database Systems", "Dr. Williams", 3, 2),
    Course("CS202", "Operating Systems", "Prof. Brown", 4, 2),
    Course("CS301", "Machine Learning", "Dr. Davis", 3, 3),
    Course("CS302", "Computer Networks", "Prof. Wilson", 3, 3),
    Course("MATH101", "Calculus", "Dr. Taylor", 4, 1),
    Course("ENG101", "Technical Communication", "Ms. Anderson", 2, 1),
]

rooms = [
    Room("A101", 60),
    Room("A102", 80),
    Room("B201", 50),
    Room("Lab1", 40),
    Room("Lab2", 35),
]

# ====================== MAIN ======================

if __name__ == "__main__":
    print("🚀 University Timetable Generator Starting...\n")
    
    timetable = Timetable()
    success = timetable.generate(courses, rooms)
    
    if success:
        timetable.display()
        print("\n✅ Timetable generated successfully!")
    else:
        print("\n❌ Failed to generate complete timetable.")
