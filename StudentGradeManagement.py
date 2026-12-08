# Import grade calculation, student input, and results display functions
from GradeCalc import get_grade
from GetStudentDetails import get_student
from ShowResult import show_results
# Store all student records as (name, marks, grade) tuples
students = []


# Collect one student record and attach its calculated grade
def collect_student_record():
    # Pass existing student names so get_student() can check duplicates and prompt for initial/last name
    existing_names = [existing[0] for existing in students]
    record = get_student(existing_names)

    # Stop collecting if the user entered "exit"
    if record is None:
        return None

    # Unpack name and marks returned by get_student()
    name, marks = record

    # Calculate grade using get_grade() from GradeCalc.py
    grade = get_grade(marks)

    # Display current student's result
    print(f"{name}, your mark is {marks} and you fall under Grade {grade}")

    # Return complete student tuple
    return name, marks, grade


# Save all collected records to student_grade_report.txt
def save_report(students):
    # Display overall report heading
    print("\nSTUDENT GRADE REPORT")

    # Create and write report to text file
    with open("student_grade_report.txt", "w") as file:
        # Write report title
        file.write("STUDENT GRADE REPORT\n\n")

        # Handle case where no student records were entered
        if not students:
            empty_msg = "No student records added."
            print(empty_msg)
            file.write(empty_msg + "\n")
        else:
            # Write and print every student's details
            for name, marks, grade in students:
                # Format report line
                report = f"Name: {name} | Marks: {marks} | Grade: {grade}"

                # Display report on screen
                print(report)

                # Save report line to text file
                file.write(report + "\n")

    # Confirm file save completion
    print("\nReport saved!")


# Run the interactive menu loop
def run_menu(students, add_student_func):
    while True:
        # Prompt user to choose an action from the menu
        print("\n--- Grade Manager Menu ---")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ").strip()

        # Option 1: Add a student record
        if choice == "1":
            record = add_student_func()
            if record is not None:
                students.append(record)

        # Option 2: Display the aligned table and summary stats
        elif choice == "2":
            show_results(students)

        # Option 3: Stop data collection, save report, and exit loop
        elif choice == "3":
            print("\nData collection stopped.")
            save_report(students)
            break

        # Handle invalid menu input
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


# Start the program when run directly
if __name__ == "__main__":
    run_menu(students, collect_student_record)