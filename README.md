# Lab Activity 3 - Object-Oriented Programming

## Title
Student Course Enrollment System

## Description

This laboratory activity demonstrates object-oriented programming in Python by implementing two related classes: `Student` and `Course`.

The `Student` class stores student information and manages course enrollment. The `Course` class stores course information and keeps track of enrolled students.

The program demonstrates object creation, method calls, relationships between objects, and prevention of duplicate course enrollment.

## Classes

### Student

The `Student` class contains:

- Student ID
- Student name
- Year level
- List of enrolled courses

Methods:

- `display_info()`
- `enroll()`
- `display_courses()`

### Course

The `Course` class contains:

- Course code
- Course name
- List of enrolled students

Methods:

- `add_student()`
- `display_course_info()`
- `display_students()`

## Test Cases

### Test Case 1 - Student Information

Displays the information of a student using the `display_info()` method.

### Test Case 2 - Course Enrollment

Enrolls multiple students into different courses using the `enroll()` method.

### Test Case 3 - Enrollment Records

Displays the courses enrolled by each student and the students enrolled in each course.

### Additional Test - Duplicate Enrollment

Attempts to enroll a student into the same course twice. The program prevents duplicate enrollment.

## How to Run

1. Open Terminal.
2. Navigate to the `Lab_Activity_3` folder.
3. Activate the Python virtual environment:

```bash
source .venv/bin/activate