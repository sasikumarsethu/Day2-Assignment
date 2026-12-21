# ==========================================
# Assignment: Student Grade Manager
# ==========================================

# Create an empty dictionary using {} to store student details
students = {}

# Get student name using the input() function
name = input("Enter Student Name: ")

# Get student marks using input() and convert to integer using int()
marks = int(input("Enter Marks: "))

# Validate whether marks are between 0 and 100 using if and or
if marks < 0 or marks > 100:

    # Display validation message using the print() function
    print("Invalid Marks! Please enter marks between 0 and 100.")

# Process valid marks using the else statement
else:

    # Check whether marks are greater than or equal to 90 using if
    if marks >= 90:

        # Assign A+ grade using the assignment operator (=)
        grade = "A+"

    # Check whether marks are greater than or equal to 80 using elif
    elif marks >= 80:

        # Assign A grade using the assignment operator (=)
        grade = "A"

    # Check whether marks are greater than or equal to 70 using elif
    elif marks >= 70:

        # Assign B grade using the assignment operator (=)
        grade = "B"

    # Check whether marks are greater than or equal to 60 using elif
    elif marks >= 60:

        # Assign C grade using the assignment operator (=)
        grade = "C"

    # Check whether marks are greater than or equal to 50 using elif
    elif marks >= 50:

        # Assign D grade using the assignment operator (=)
        grade = "D"

    # Assign F grade for marks below 50 using else
    else:
        grade = "F"

    # Check whether marks are greater than or equal to 50 using if
    if marks >= 50:

        # Assign Pass using the assignment operator (=)
        result = "Pass"

    # Assign Fail for marks below 50 using else
    else:
        result = "Fail"

    # Store student details using a nested dictionary
    # Use student name as the dictionary key
    students[name] = {
        "Marks": marks,
        "Grade": grade,
        "Result": result
    }

    # Display a new line using the \n escape sequence
    # Display the heading using the print() function
    print("\n===== Student Grade Details =====")

    # Display student name using the print() function
    print("Student Name  :", name)

    # Display student marks using the print() function
    print("Student Marks :", marks)

    # Display student grade using the print() function
    print("Student Grade :", grade)

    # Display student result using the print() function
    print("Student Result:", result)

    # Display all stored student details using the print() function
    print("\nStudent Record:", students)