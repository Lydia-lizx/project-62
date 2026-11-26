#part 1: store five names in and their scores in a dictionary
grades = {
    "Lydia": 100,
    "John": 90,
    "Emma": 95,
    "Michael": 85,
}
#part 2: works out average with a loop: for loop and len()

total = 0 
for score in grades:
    total += grades[score]
average = total / len(grades)
print("The average score is:", average)

#find the highest score with a loop: looping over a dictionary 

top_name = ""
top_score = 0
for score in grades:
    if grades[score] > top_score:
        top_name = score
        top_score = grades[score]
print("The student with the highest score is:", top_name)
#looks up a student by name
choice = input("Enter a student's name to look up their score: ")
print(grades.get(choice, "Student not found."))