from student import *
import unittest

class testClass(unittest.TestCase):
    
        #CASE 1    
    def test_grade_1(self):
        a=GraduateStudent("Mustafa Hazem",2600108,"EEE")
        a.add_grades(80)
        a.add_grades(90)
        a.add_grades(100)
        self.assertEqual(a.calculate_average(),90)

        #CASE 2    
    def test_grade_2(self):
        b=UngraduateStudent("Mustafa Ahmed",2600110,"PRO")
        self.assertEqual(b.add_grades(-1),"Grade invalid")
        self.assertEqual(b.add_grades(101),"Grade invalid")

        #CASE 3
    def test_grade_validity_1(self):
        c=GraduateStudent("Hazem",2600500,"ABC")
        self.assertEqual(c.calculate_average(),0)


        #CASE 4
    def test_file_readable(self):
       d=UngraduateStudent("Mustafa",2500140,"LBC")
       d.add_grades(70)
       d.add_grades(75)
       d.add_grades(80)

       e=GraduateStudent("Amir",2500800,"BBB")
       students=[d,e]
       e.add_grades(75)
       e.add_grades(80)
       e.add_grades(85)

       save_students([d,e],"students.txt")
       loaded=read_students("students.txt")

       self.assertEqual(len(loaded),2) #verify number of students
       
       # Student 1
       self.assertIsInstance(loaded[0],UngraduateStudent)   #Class
       self.assertEqual(loaded[0].name,"Mustafa")           #Name
       self.assertEqual(loaded[0].student_id,"2500140")     #Student ID
       self.assertEqual(loaded[0].major,"LBC")              #Major
       self.assertEqual(loaded[0].get_grades(),[70,75,80])  #Grades
       
       #Student 2
       self.assertIsInstance(loaded[1],GraduateStudent)     #Class
       self.assertEqual(loaded[1].name,"Amir")              #Name
       self.assertEqual(loaded[1].student_id,"2500800")     #Student ID
       self.assertEqual(loaded[1].program_title,"BBB")      #Program Title
       self.assertEqual(loaded[1].get_grades(),[75,80,85])  #Grades

        #CASE 5
    def test_file_not_exist(self):
        self.assertEqual(read_students("missing_file.txt"),[])

    def test_find_student(self):
        d=UngraduateStudent("Mustafa",2500140,"LBC")
        d.add_grades(70)
        d.add_grades(75)
        d.add_grades(80)
    
        e=GraduateStudent("Amir",2500800,"BBB")
        students=[d,e]
        e.add_grades(75)
        e.add_grades(80)
        e.add_grades(85)
        
        save_students([d,e],"students.txt")
        loaded=read_students("students.txt")
        self.assertEqual(find_student(loaded,"2500140"),loaded[0])
        self.assertEqual(find_student(loaded,"1"),None)
    
if __name__=="__main__":
    unittest.main()