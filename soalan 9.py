name = input("What is your name?\n")

physic_mark = int(input("Insert your physic mark:"))
chemistry_mark = int(input("Insert your chemistry mark:"))
compsci_mark = int(input("Insert your compsci mark:"))

total_mark = physic_mark + chemistry_mark + compsci_mark
average_marks = round(total_mark /3 , 2)

print( name , "total mark is" , total_mark , "and the average mark is" , average_marks)