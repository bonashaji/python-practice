maths=int(input("Maths mark="))
science=int(input("Science mark="))
english=int(input("English mark="))
total=maths+science+english
average=total/3
print("Total marks=",total)
print("Average of marks=",average)
if average>=40:
    print("Pass")
else:
    print("Fail")    