class Student:
    def __init__(self, student_id, name, year_level):
        self.student_id = student_id
        self.name = name
        self.year_level = year_level
        self.enrolled_courses = []

    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Year Level: {self.year_level}")

    def enroll(self, course):
        if course not in self.enrolled_courses:
            self.enrolled_courses.append(course)
            course.add_student(self)
            print(f"{self.name} successfully enrolled in {course.course_code}.")
        else:
            print(f"{self.name} is already enrolled in {course.course_code}.")

    def display_courses(self):
        print(f"\nCourses enrolled by {self.name}:")
        
        if not self.enrolled_courses:
            print("No courses enrolled.")
        else:
            for course in self.enrolled_courses:
                print(f"- {course.course_code}: {course.course_name}")


class Course:
    def __init__(self, course_code, course_name):
        self.course_code = course_code
        self.course_name = course_name
        self.students = []

    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)

    def display_course_info(self):
        print(f"Course Code: {self.course_code}")
        print(f"Course Name: {self.course_name}")
        print(f"Number of Students: {len(self.students)}")

    def display_students(self):
        print(f"\nStudents enrolled in {self.course_code}:")
        
        if not self.students:
            print("No students enrolled.")
        else:
            for student in self.students:
                print(f"- {student.name} ({student.student_id})")


def main():
    # Create Student objects
    student1 = Student("202610001", "Justin Louis P. Paz", 2)
    student2 = Student("202610002", "Jaizel Briones", 2)
    student3 = Student("202610003", "Alex Santos", 1)

    # Create Course objects
    course1 = Course("CPE106L", "Software Design Laboratory")
    course2 = Course("CPE104", "Data Structures and Algorithms")

    # --------------------------------------------------
    # TEST CASE 1: Display student information
    # --------------------------------------------------
    print("=" * 50)
    print("TEST CASE 1: STUDENT INFORMATION")
    print("=" * 50)

    student1.display_info()

    # --------------------------------------------------
    # TEST CASE 2: Enroll students in courses
    # --------------------------------------------------
    print("\n" + "=" * 50)
    print("TEST CASE 2: COURSE ENROLLMENT")
    print("=" * 50)

    student1.enroll(course1)
    student2.enroll(course1)
    student3.enroll(course2)

    # --------------------------------------------------
    # TEST CASE 3: Display enrolled courses and students
    # --------------------------------------------------
    print("\n" + "=" * 50)
    print("TEST CASE 3: ENROLLMENT RECORDS")
    print("=" * 50)

    student1.display_courses()
    student2.display_courses()
    student3.display_courses()

    print("\n" + "-" * 50)

    course1.display_course_info()
    course1.display_students()

    print("\n" + "-" * 50)

    course2.display_course_info()
    course2.display_students()

    # --------------------------------------------------
    # Additional test: Prevent duplicate enrollment
    # --------------------------------------------------
    print("\n" + "=" * 50)
    print("ADDITIONAL TEST: DUPLICATE ENROLLMENT")
    print("=" * 50)

    student1.enroll(course1)


if __name__ == "__main__":
    main()