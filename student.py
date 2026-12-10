class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grade = []

    def get_grades(self):
        return self.__grade
    
    def add_grades(self, grade):
       if 100>=grade>=0:  
         self.__grade.append(grade)
         return "Grade added"
       else:
         return "Grade invalid"
    
    def calculate_average(self):
       if len(self.__grade)==0:  
         return 0
       else:
         avg=sum(self.__grade)/len(self.__grade)
         return avg

    def calculate_grade(self):
       avg=self.calculate_average()
       if avg==0:  
         return "N/A"
       else:
         if avg>=90:
           return "A"
         elif avg>=80:
           return "B"
         elif avg>=70:
           return "C"
         elif avg>=60:
           return "D"
         else:
           return "F"

    def display_info(self):
         print("\nName: ",self.name)
         print("Student ID: ",self.student_id)
         print("Grade: ",self.__grade)
         print("Average grade: ",round(self.calculate_average(), 2))
         print(f"Calculated grade: {self.calculate_grade()}")

    def grades_sort(student_list):
      n=len(student_list)
      for i in range(n-1):
          for j in range(n-i-1):
             if student_list[j].calculate_average()>student_list[j+1].calculate_average():
                student_list[j],student_list[j+1]=student_list[j+1],student_list[j]
      return student_list

class UngraduateStudent(Student):
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major=major
    
    def display_info(self):
        super().display_info()
        print("Major:", self.major)

class GraduateStudent(Student):
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title=program_title
        
    def display_info(self):
        super().display_info()
        print("Program Title:", self.program_title)

def save_students(students, filename):
    file = open(filename, "w")                       # open for writing
    for s in students:
        if isinstance(s, GraduateStudent):
            kind, extra = "Graduate", s.program_title
        elif isinstance(s, UngraduateStudent):
            kind, extra = "Undergraduate", s.major
        else:
            kind, extra = "Student", ""
        grades = ";".join(str(g) for g in s.get_grades())
        file.write(kind + "," + s.name + "," + str(s.student_id) + "," + extra + "," + grades + "\n")
    file.close()                                      # always close the file
    print("Saved", len(students), "students to", filename)

def read_students(filename):
    students = []
    try:
        file = open(filename, "r")                    # open for reading
        for line in file:
            line = line.strip()
            if line == "":
                continue
            kind, name, student_id, extra, grades = line.split(",")
            if kind == "Graduate":
                s = GraduateStudent(name, student_id, extra)
            elif kind == "Undergraduate":
                s = UngraduateStudent(name, student_id, extra)
            else:
                s = Student(name, student_id)
            if grades != "":
                for g in grades.split(";"):
                    s.add_grades(float(g))
            students.append(s)
        file.close()                                  # always close the file
    except FileNotFoundError:
        print("Error: the file", filename, "does not exist")
    return students

#Essential functions for RaspberryPi program uploading 
def find_student(students, student_id):
    target_id = student_id.strip()
    for s in students:
        if s.student_id == target_id:
            return s
    return None

def rasp_add_student(students):
    name = input("Student full name: ").strip()
    if not name:
        print("Name is required.")
    student_id = None
    while student_id==None:
        student_id = input("Student ID: ").strip()
        if find_student(students, student_id):
            print(f"A student with ID '{student_id}' already exists.")
        elif not student_id:
            print("Student ID is required.")
        else: 
            print("Student type: (1) Undergraduate or (2) Graduate")
            kind = input("Select type (1 or 2): ").strip()
            if kind == "1":
                major = input("Major: ").strip()
                student = UngraduateStudent(name, student_id, major)
            elif kind == "2":
                program = input("Program title: ").strip()
                student = GraduateStudent(name, student_id, program)
            students.append(student)
            print(f"Added {student.name} (ID: {student.student_id}).")   

def rasp_enter_grades(students):
    student_id = input("Enter Student ID to add grades: ").strip()
    student = find_student(students, student_id)
    if not student:
        print(f"No student found with ID '{student_id}'. Add a student or retrieve records first.")
    print(f"Entering grades for {student.name} (type 'done' to finish):")
    while True:
        raw = input("Grade (0-100 or 'done'): ").strip()
        if raw.lower() == "done":
            break
        elif raw.isdigit():
            print(student.add_grades(int(raw)))

def rasp_menu():
    students = []
    while True:
        print("\n=== Teacher Gradebook ===")
        print("1. Retrieve records & View all students (sorted by average)")
        print("2. Add a student")
        print("3. Enter grades")
        print("4. Save records")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "2":
            rasp_add_student(students)
        elif choice == "3":
            rasp_enter_grades(students)
        elif choice == "4":
            custom_name = input(f"Class Name [example: Students]: ").strip()
            save_students(students, custom_name)
        elif choice == "1":
            custom_name = input(f"Class name: ").strip()
            loaded = read_students(custom_name)
            if loaded:
                students = loaded
            if not students:
                print("No student records to display.")
            else:
                for s in Student.grades_sort(students):
                    s.display_info()
        elif choice == "5":
            print("Exiting gradebook.")
            break
        else:
            print("Invalid option. Enter a number from 1 to 5.")

if __name__ == "__main__":
    rasp_menu()