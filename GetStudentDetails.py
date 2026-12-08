def get_student(students):
    # Create a lowercase list of existing student names for case-insensitive checking
    existing_names = [existing.lower() for existing in students]

    # Loop until a valid and unique student name is entered
    while True:
        # Prompt the user to enter the student's name or "exit" to stop
        name = input('\nEnter your Name (or "exit" to end): ').strip()

        # Check if the user wants to exit the program
        if name.lower() == "exit":
            return None

        # Ensure the name is not left blank
        if not name:
            print("Name cannot be empty.")
            continue

        # Check if the entered name already exists in the records
        if name.lower() in existing_names:
            print(f'"{name}" already exists. Enter the name with an initial or last name.')

            # Loop until the user enters a unique name with an initial or last name
            while True:
                # Prompt for the full name with an initial or last name
                full_name = input('Enter full name with initial/last name (or "exit" to end): ').strip()

                # Allow the user to exit from this prompt as well
                if full_name.lower() == "exit":
                    return None

                # Ensure the full name is not empty
                if not full_name:
                    print("Name cannot be empty.")
                    continue

                # Check if the updated name with initial/last name also exists
                if full_name.lower() in existing_names:
                    print(f'"{full_name}" also already exists. Try a different initial or last name.')
                    continue

                # Save the unique full name and exit the inner loop
                name = full_name
                break

        # Exit the name loop once a valid unique name is ready
        break

    # Loop until valid marks between 0 and 100 are entered
    while True:
        try:
            # Prompt the user to enter marks and convert the input to an integer
            marks = int(input("Marks (0-100): "))

            # Verify that the marks fall within the valid range of 0 to 100
            if not 0 <= marks <= 100:
                print("Marks must be between 0 and 100.")
                continue

            # Return the validated student name and marks as a tuple
            return name, marks

        # Handle non-numeric input (e.g., letters or symbols)
        except ValueError:
            print("Enter valid marks.")
