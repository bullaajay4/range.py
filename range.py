#range()
#start-stop-step
'''for i in range(5):
    print(i)'''


'''for i in range(10,20):
    print(i)'''

'''for i in range(0,20,2):
    print(i,end=" ")'''

'''for i in range(5,50,5):
    print(i,end=" ")'''

'''for i in range(3,30,3):
    print(i,end=" ")'''

while True:
        marks=int(input("enter the marks"))
        if marks in range(91,101):
            print("Grade-A")
        elif marks in range(81,91):
            print("Grade-B")
        elif marks in range(71,81):
            print("Grade-C")
        elif marks in range(61,71):
            print("Grade-C")
        elif marks in range(50,71):
            print("Grade-D")
        else:
            print("fail,study well......")

        
        

