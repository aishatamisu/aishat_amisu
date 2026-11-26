def get_grade(score):
    if score >= 70:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    else:
        return "F", 0


def get_class(gpa):
    if gpa >= 4.50:
        return "First Class"
    elif gpa >= 3.50:
        return "Second Class Upper"
    elif gpa >= 2.40:
        return "Second Class Lower"
    elif gpa >= 1.50:
        return "Third Class"
    elif gpa >= 1.00:
        return "Pass"
    else:
        return "Fail"


def ask_score():
    while True:
        try:
            score = float(input("  Enter score (0 - 100): "))
            if score < 0 or score > 100:
                print("  Invalid score! It must be between 0 and 100.")
            else:
                return score
        except ValueError:
            print("  Invalid input! Enter a number.")


def ask_credit_unit():
    while True:
        try:
            unit = int(input("  Enter credit unit (e.g. 3): "))
            if unit <= 0:
                print("  Credit unit must be greater than 0.")
            else:
                return unit
        except ValueError:
            print("  Invalid input! Enter a whole number.")


def ask_number_of_courses():
    while True:
        try:
            number = int(input("How many courses are you offering? "))
            if number <= 0:
                print("You must offer at least 1 course.")
            else:
                return number
        except ValueError:
            print("Invalid input! Enter a whole number.")


def main():
    print("===== CGPA CALCULATOR =====")

    
    name = ""
    while name == "":
        name = input("What is your name? ").strip()

    department = ""
    while department == "":
        department = input("What is your department? ").strip()

    
    number_of_courses = ask_number_of_courses()

    
    total_units = 0
    total_points = 0
    results = []

    for i in range(1, number_of_courses + 1):
        print("\nCourse", i, "of", number_of_courses)
        code = input("  Enter course code (e.g. CSC 101): ").strip().upper()
        unit = ask_credit_unit()
        score = ask_score()

        grade, point = get_grade(score)
        grade_points = unit * point

        total_units += unit
        total_points += grade_points
        results.append((code, unit, score, grade, point, grade_points))

    
    gpa = total_points / total_units

   
    print("\n" + "=" * 55)
    print("Name       :", name)
    print("Department :", department)
    print("=" * 55)
    print("Course\tUnit\tScore\tGrade\tPoint\tGP")
    for r in results:
        print(f"{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\t{r[4]}\t{r[5]}")
    print("=" * 55)
    print("Total Credit Units :", total_units)
    print("Total Grade Points :", total_points)
    print("GPA                :", round(gpa, 2))
    print("Class of Degree    :", get_class(gpa))


main()
