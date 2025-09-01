def get_valid_input(prompt, min_value, max_value):
    while True:
        try:
            value = float(input(prompt))
            if min_value <= value <= max_value:
                return value
            else:
                print(f"Please enter a value between {min_value} and {max_value}.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def main():
    # Input data
    absences = int(input("Enter the number of absences: "))
    
    # Check for failed due to absences
    if absences >= 4:
        print("FAILED due to excessive absences.")
        return
    
    prelim_exam = get_valid_input("Enter Prelim Exam Grade (0-100): ", 0, 100)
    quizzes_grade = get_valid_input("Enter Quizzes Grade (0-100): ", 0, 100)
    requirements_grade = get_valid_input("Enter Requirements Grade (0-100): ", 0, 100)
    recitation_grade = get_valid_input("Enter Recitation Grade (0-100): ", 0, 100)
    
    # Attendance Calculation
    attendance = 100 - (10 * absences)
    attendance = max(attendance, 0)
    
    # Class Standing Calculation
    class_standing = (0.4 * quizzes_grade) + (0.3 * requirements_grade) + (0.3 * recitation_grade)
    
    # Prelim Grade Calculation
    prelim_grade = (0.6 * prelim_exam) + (0.1 * attendance) + (0.3 * class_standing)
    
    print(f"\nPrelim Grade: {prelim_grade:.2f}")
    
    if prelim_grade < 75:
        print("FAILED due to Prelim Grade.")
        return
    
    # Midterm and Final
    midterm_grade = get_valid_input("Enter Midterm Grade (0-100): ", 0, 100)
    final_exam_grade = get_valid_input("Enter Final Exam Grade (0-100): ", 0, 100)
    
    overall_grade = (0.2 * prelim_grade) + (0.3 * midterm_grade) + (0.5 * final_exam_grade)
    
    print(f"\nOverall Grade: {overall_grade:.2f}")
    if overall_grade >= 90:
        print("Congratulations! You're on the Dean's List!")
    elif overall_grade >= 75:
        print("You passed!")
    else:
        print("FAILED overall.")

if __name__ == "__main__":
    main()
