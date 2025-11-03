#  --- Student Grading System ---
 
print(" Welcome to the Student Grading System " )
 
students = []
 
#While loop
 
 
while True:
    name = input("\nEnter student name (or typr 'done' to finish):    ")
    if name.lower()  == 'done':
        break # exist the while loop
   
    #Get the marks for  4 subjects
    marks = []
    for i in range(1, 5):
        score = float(input(f"Enter marks for the subject {i}:   "))
        marks.append(score)
       
        # Calculate the average score
       
    average = sum(marks) / len(marks)
   
    # Assign a grade based on the average
    if average >= 80 :
        grade = "A"
       
    elif average >= 70 :
        grade = "B"
       
    elif average >= 60 :
        grade = "C"
       
    elif average >= 50 :
        grade = "D"
       
    else:
        grade = "E"
   
   
    # Storing student info in dictionary
    student = {"name": name, "average": average, "grade": grade}
    students.append(student)
   
   
    # Display the Results
    print("\n Class Results:  ")
    print("-" * 40)
   
   
    #Using for loop to display the grades for each student
   
    for s in students:
        print(f"{s['name']:<15}  | avg: {s['average']: .2f}  | Grade: {s['grade']}")
    print("-" * 40)
    print("The Grading is Complete. Thank you!")
 