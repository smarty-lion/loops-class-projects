atendance=int(input("enter the atendance percentage :"))
if atendance >= 75:
    md=input("do you have a medical certificate(y or n)")

    if md=="y":
        print("you are alowed for the exam")
    else:
        print("please get the medical certificate")


else:
    print("your are not eligible for the exam")
