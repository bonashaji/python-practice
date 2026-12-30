x=int(input("How many students are there? "))
for i in range(x):
    print("Student",i+1)
    maths=int(input("Maths mark="))
    science=int(input("Science mark="))
    english=int(input("English mark="))
    if maths<0 or maths>100 or science<0 or science>100 or english<0 or english>100:
        print("Invalid marks")
    else:
        total = maths + science + english
        average = total/3
        print("Total marks=",total)
        print("Average of marks=",round(average,2))
        if average >= 80:
            print("Grade=A")
        elif average >= 60:
            print("Grade=B")
        elif average >= 40:
            print("Grade=C")
        else:
            print("Fail")            