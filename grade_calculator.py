import csv
import os
#calculate average
def calc_avg(total_marks, num_subjects):
    avg= total_marks / num_subjects
    return avg

#assign grade based on average
def assign_grade(avg):
    if avg >= 80:
        grade = "A"
    elif avg >= 70:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    elif avg >= 50:
        grade = "D"
    else:
        grade = "F"
    return grade

#assign remarks
def assign_remarks(grade):
    if grade == "A":
        remarks = "Excellent"
    elif grade == "B":
        remarks = "Good"
    elif grade == "C":
        remarks = "Average"
    elif grade == "D":
        remarks = "Pass"
    else:
        remarks = "Fail"
    return remarks

#display student results
def display_result(name, marks_list, avg, grade, remarks):
    print("-----------------------------")
    print("         RESULT")
    print("-----------------------------")
    print(f"Name:     {name}")
    # Hint: to show marks as "78, 85, 92"
    # use ", ".join() but it needs strings not numbers
    # Hint: str(mark) converts a number to string
    # Hint: [str(mark) for mark in marks_list] converts the whole list
    print(f"Marks:    {', '.join([str(mark) for mark in marks_list])}")
    print(f"Average:  {avg:.2f}")
    print(f"Grade:    {grade}")
    print(f"Remarks:  {remarks}")
    print("-----------------------------")


#show summary of all students
def show_summary(all_students):
    print("\n")
    print("=" * 45)
    print("           ALL STUDENTS SUMMARY")
    print("=" * 45)
    print(f"{'Name':<15} {'Average':<10} {'Grade':<8} {'Remarks'}")
    print("-" * 45)
    
    for student in all_students:
        print(f"{student['name']:<15} {student['average']:<10.2f} {student['grade']:<8} {student['remarks']}")
    
    print("=" * 45)
    print(f"Total Students: {len(all_students)}")



def save_to_csv(all_students):
    
    # check if file already exists before opening
    file_exists = os.path.exists("results.csv")
    
    with open("results.csv", "a", newline="") as file:
        writer = csv.writer(file)
        
        # only write header if file is new
        if not file_exists:
            writer.writerow(["Name", "Marks", "Average", "Grade", "Remarks"])
        
        for student in all_students:
            marks_str = ", ".join([str(m) for m in student["marks"]])
            writer.writerow([
                student["name"],
                marks_str,
                student["average"],
                student["grade"],
                student["remarks"]
            ])
    
    print("Results saved to results.csv successfully!")

 
#=====MAIN PROGRAM=====
def main(all_students):
    #ask for student's name
    name = input("Enter the student's name: ")

    #ask for student's number of subjects
    num_subjects = int(input("Enter the number of subjects: "))

    #for loop to ask for each mark for a subject
    total_marks = 0
    marks_list = []
    # all_students is passed as a parameter to main() so we can add each student to it

    for i in range(num_subjects):
        marks = float(input(f"Enter marks for subject {i+1}: "))
        total_marks += marks
        marks_list.append(marks)

    # Now call functions in order
    avg = calc_avg(total_marks, num_subjects)
    grade = assign_grade(avg)
    remarks = assign_remarks(grade)
    display_result(name, marks_list, avg, grade, remarks)



    student = {
        "name": name,
        "marks": marks_list,
        "average": avg,
        "grade": grade,
        "remarks": remarks
    }
    all_students.append(student)

    another_stud=input("Do you want to add another student? (yes or no): ").lower()

    if another_stud == "yes":
        main(all_students)  # Call main() again to add another student
    else:
        show_summary(all_students)
        save_to_csv(all_students)

#====START PROGRAM====
all_students = []  # This will hold all student records
main(all_students)  # Start the first student entry

 

