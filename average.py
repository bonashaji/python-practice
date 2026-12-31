marks=[]
for i in range(5):
    mark=int(input("Enter the mark:"))
    marks.append(mark)
print(marks)
print("Average=",sum(marks)/len(marks))    
print("Maximum mark=",max(marks))
print("Minimum mark=",min(marks))
passed=0
for mark in marks:
    if mark>=40:
        passed+=1
print("Passed=",passed)        