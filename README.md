# Student Grade Management System

![image](image.png) 

##### System description



The Student Grade Management System is a python software created for the teachers to help facilitate and manage student information and grades where they can enter student data, add, retrieve and validate the student's grades, compute their averages, sort the data, and save and load the list of students made. The software features object-oriented programming (OOP), python coding practices, structures testing, and usage of RaspberryPi for deployment.

##### 

##### Code breakdown of the system



the program coding is divided into 3 sections:

1. The student aspect
2. Record management
3. RaspberryPi interface

###### 

###### The student aspect



The purpose of this section is to organize and display the student information as well as calculate the average and sort accordingly by setting the parameters and requirement of the data entered by the teacher



*class Student:*



the blueprint for creating Student objects through usings the constructor method. It can be seen that 3 instances has been made:
self.name and self.student\_id which are public instance attributes and self.\_\_grade which is a a private instance attributes

The class helps in building the structure by representing the following methods that are essentional to the whole code:



* *get\_grades* - safely provides a read\_only access to the private attribute self.\_\_grade
* *add\_grades -* method that helps by validating and appending new grades to the private grade list. The method also ensures that the grades falls between 0 and 100 and after validation, the user will be provided the message of "Grade added" or "Grade invalid"
* *calculate\_average -* method that helps calculate the average of all the grades added. If the method was used without adding any grades, it will be return the average as 0
* *calculate\_grade -* method that returns the appropriate letter grade based on the calculated student average which is returned value recieved from the previous method (calculate\_grade)
* *display\_info -* method helps format and print the student's complete information and grade summary by including their name, ID, all grades, average grade (rounded to decimal points) and final grade mark
* *grades\_sort -* a standalone method uses a bubble sort algorithm to order a list of students based on their average grade they got in ascending order.



* *class UngraduateStudent \& class GraduateStudent:* A subclass of the parent class Student where the inherit a attributes from the parent class (self.name = name, self.student\_id \& self.\_\_grade) and adding unique attributes specific for each subclass:



&#x09;self.major for UngraduateStudent subclass

&#x09;self.program\_title for GraduateStudent subclass

###### 

###### Record management



The only job for this section is saving, retrieving and finding information of the students through a .txt file created in the same repository as the software program

* *save\_students-* Function exports a list of student objects into organized and structured data in a .txt file. The data is saved as the following format:

&#x09;kind,name,student\_id,extra,grades

* *read\_students -* Function reads a saved .txt file created previously through save\_student function and exports the data as list to be able to used while also handling non-existent files.
* *find\_student -* Function that looks up a student's ID from a list of students. Return None back if the student ID is not found which is very useful for a future function



###### RaspberryPI interface



To assist in making the software user friendly, The following section helps display the program in easy and accessible manner where the instructions are understandable and clear



* *rasp\_add\_student* - function interactively gathers new student information and appends it the list
* *rasp\_enter\_grades -* function interactively records grades of saved students in a list and when the process is complete, the user may type 'done' to end the grade recording process
* *rasp\_menu:*

&#x09;function is regarded as the interactive front face of the whole management system console in a form of a continuous loop where the user has access to the following branches:



1. Retrieve records \& View all students (sorted by average)
2. Add a student
3. Enter grades
4. Save records
5. Exit



##### Testing



To make sure that everything works in order, the "student\_ut.py" file is created to ensure that all functions and methods all work in order.
The following testing functions are made to verify the functionality of the code and ensure a smooth running code:

*class testClass:*



Defines the testing atmospheres to run checks on all the functions created using the tests presented below:



test\_grade\_1 - validates if student receives the correct average

test\_grade\_2 - Validates grades since should always be between 0 and 100, and Invalid grades are rejected.

test\_grade\_validity\_1 - Checks that a student with no grades is handled correctly.

test\_file\_readable - Checks that A file containing student information is read correctly

test\_file\_not\_exist - Ensures that missing .txt `file does not crash the program

test\_find\_student - Varifies that the searched for Students ID either matches with one of the students or not

##### 

##### Usage



The way to use the program is simple but requires step by step organization to ensure smooth performance:

You start at the front page and is give 4 options as seen below, as it better to start in the order as displayed:



1. ###### Retrieve records \& View all students (sorted by average)



If the teacher wants to retrieve a previously recorded list of students



Class Name \[example: Students]:

type in the save file's name to display the full information of all students recorded



2. ###### Add a student



To add new students, the following required information has to be available and the console will ask you to enter each one step-to-step:

* Student full name:                              (Enter the Student's name)
* Student ID:                                     (Student's Unique ID)
* Student type: (1) Undergraduate or (2) Graduate
Select type (1 or 2):                           (Choose the Student type)
\~For Undergraduate Students
* Major:                                          (Enter Student's Major)
\~For Graduate Students
* Program:                                        (Enter Student's Program)



3. ###### Enter grades



Enter a saved student's ID

* Enter Student ID to add grades:                 (Enter the Student's ID)
* Entering grades for {student\_name} (type 'done' to finish):
Grade (0-100 or 'done'):                        (Enter Student grade or       type 'done' when complete)



4. ###### Save records



Enter what you want the list of students to be save as

* Class Name \[example: Students]:                 (Enter the student list name)



5. ###### Exit



Option where it exits the gradebook



##### Deployment instructions



To deploy the software, you need to do the following steps in CMD page:



Clone the project:



'''cmd
git clone https://github.com/ma2600108/assessment 
'''



Enter the repository:



'''cmd 
cd assessment 
'''



send file to the raspberryPi by using its IP address:



'''cmd
scp student.py pi@###.###.###.###:/home/pi/Desktop/ 
'''



find and Run the program:



'''cmd
find ~ -name "student.py"
python3 -m student.py 
'''

