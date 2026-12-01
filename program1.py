name=input("Enter your name: ")
n=int(input("enter the no of subjects"))
total=0
for i in range(1,n+1):
    marks=int(input("Enter marks for subject {}: ".format(i)))
    total += marks
percentage=total/n
if percentage >= 90:
    print("Grade: A") 
    performance="outstanding"  
elif percentage >= 80:
    print("Grade: B")
    performance="good"
elif percentage >= 70:
    print("Grade: C")
    performance="average"
elif percentage >= 60:
    print("Grade: D")
    performance="below_average"
elif percentage >= 50:
    print("Grade: E")
    performance="poor"
else:
    print("Grade: F")
    performance="fail"
print("student name: ", name)
print("Total marks: ", total)
print("Percentage: ", percentage)
print("Performance: ", performance)
