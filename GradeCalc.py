# Function to calculate the grade based on marks
def get_grade(marks):
    # Grade A: 90 and above
    if marks >= 90:
        return "A"

    # Grade B: 80 to 89
    elif marks >= 80:
        return "B"

    # Grade C: 70 to 79
    elif marks >= 70:
        return "C"

    # Grade D: 60 to 69
    elif marks >= 60:
        return "D"

    # Grade E: below 60
    else:
        return "E"