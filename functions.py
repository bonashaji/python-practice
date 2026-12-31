def get_grade(average):
    if average >= 80:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 40:
        return "C"
    else:
        return "Fail"
marks=[]
for i in range(3):
    mark=int(input(f"Enter mark {i+1}:"))
    marks.append(mark)

average = sum(marks)/len(marks)
print("Average=",average)
print("Grade=",get_grade(average))    