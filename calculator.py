import addition
import subtraction
import multiplication
import division
import mod_division

operations=(
    "1.Addition \n",
    "2.subtraction \n",
    "3.Multiplication \n",
    "4.Division \n",
    "5.Modulus division \n",
)
#main function
if __name__=="__main__":
    print(*operations)
    choice=int(input("Please select your operation: "))
    if choice==1:
        a,b=map(int,input("please enter 2 values:").split())
        res=addition.add(a,b)
        print(res)
    elif choice==2:
        a,b=map(int,input("please enter 2 values:").split())
        res=subtraction.sub(a,b)
        print(res)
    elif choice==3:
        a,b=map(int,input("please enter 2 values:").split())
        res=multiplication.multiplication(a,b)
        print(res)
    elif choice==4:
        a,b=map(int,input("please enter 2 values:").split())
        res=division.division(a,b)
        print(res)
    elif choice==5:
        a,b=map(int,input("please enter 2 values:").split())
        res=mod_division.mod_division(a,b)
        print(res)
    else:
        print("please enter the valid operation")
