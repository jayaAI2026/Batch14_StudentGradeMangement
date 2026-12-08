# Display an aligned table of students along with average, highest, and lowest marks
def show_results(students):
    # Handle the case where no student records have been added yet
    if not students:
        print("\nNo student records available.")
        return

    # Print aligned table headers
    print(f"\n{'Name':<10} {'Mark':>5} {'Grade':>6}")

    # Extract marks list to compute summary statistics
    marks_list = []

    # Print each student's name, mark, and grade in aligned columns
    for name, mark, grade in students:
        print(f"{name:<10} {mark:>5} {grade:>6}")
        marks_list.append(mark)

    # Calculate average rounded to 1 decimal place, highest, and lowest marks
    average = sum(marks_list) / len(marks_list)
    highest = max(marks_list)
    lowest = min(marks_list)

    # Display summary line matching the expected output format
    print(f"Average: {average:.1f}   Highest: {highest}   Lowest: {lowest}")

