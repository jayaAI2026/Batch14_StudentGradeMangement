Student Grade Management System
A simple Python program to add students, calculate grades, view results,
and save a report.
Files
- StudentGradeManagement.py -- Main program and menu.
- GetStudentDetails.py -- Gets the student's name and marks.
- GradeCalc.py -- Calculates the grade.
- ShowResult.py -- Displays results and class statistics.
Requirements
- Python 3
- Keep all four Python files in the same folder.
Run the program
Open a terminal in the project folder and run:
python StudentGradeManagement.py
Menu options
1. Add Student -- Enter a student's name and marks (0--100).
2. Show Results -- View student names, marks, grades, average,
   highest, and lowest marks.
3. Exit -- Save the report and close the program.
Grade rules
  Marks     Grade
  90--100   A
80--89    B
70--79    C
60--69    D
0--59     E
Report
When you choose Exit, the program saves the student details in:

student_grade_report.txt

The report is saved in the current working folder. A report from an
earlier run with the same name will be overwritten.