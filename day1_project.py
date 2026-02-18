
import math

def string_operation():
    while True:
        print("\n\n========String Operation=========")
        print("1. Concatetion Operation")
        print("2. Convert Uppercase Operation")
        print("3. Convert Lowercase Operation")
        print("4. Calculate Length Operation")
        print("5. Convert String to Digit Operation")
        print("0. Back To main Menu")
        
        choice = input("\n\nEnter your choice : ")
        
        if(choice=="1") :
            s1=input("Enter first string : ")
            s2=input("Enter second string : ")
            print(" Result : ", s1+s2)
        elif(choice=="2") :
            s=input("Enter your string : ")
            print("Result : ",s.upper())
        elif(choice=="3") :
            s=input("Enter your string : ")
            print("Result : ",s.lower())
        elif(choice=="4") :
            s=input("Enter your string : ")
            print("Result : ",len(s))
        elif(choice=="5") :
            s=input("Enter numeric string : ")
            if(s.isdigit()):
                print("Converted in number : ",int(s))
            else :
                print("Invalid String type")
        elif(choice=="0"):
            break
        else:
            print("Invalid choice")
            
            
def number_operation():
    while True:        
        print("\n\n========Number Operation=========")
        print("1. Addition Operation")
        print("2. Subtract Operation")
        print("3. Multiapplication Operation")
        print("4. Division Operation")
        print("5. Modulas Operation")
        print("6. Power Operation")
        print("7. Square Root Operation")
        print("8. Convert Number to Digit Operation")
        print("0. Back To main Menu")
        
        choice = input("\n\nEnter your choice : ")
        
        if choice in ["1","2","3","4","5","6"] :
            s1=int(input("Enter first Number : "))
            s2 = int(input("Enter second number : "))
            
            if(choice=="1"):
                print("Result : ", s1+s2)
            elif(choice=="2"):
                print("Result : ", s1-s2)
            elif(choice=="3"):
                print("Result : ", s1*s2)
            elif(choice=="4"):
                if(s2==0):
                    print("Divition is not possible")
                else :
                    print("Result : ", s1/s2)
            elif(choice=="5"):
                print("Result : ", s1%s2)
            elif(choice=="6"):            
                print("Result : ", s1**s2)
        elif(choice=="7"):
            s=int(input("Enter a number : ",))
            if(s>=0):
                print("Result : ", math.sqrt(s))
            else:
                print("Invalid number")
        elif(choice=="8"):
            s=int(input("Enter a number : "))
            print("Result ",str(s))
        elif(choice=="0"):
            break
        else:
            print("Invalid choice")

        
def main():
    while True:
        print("\n\n=========Mini Basic Operation Project=====")   
        print("1. Choice String Oparation")     
        print("2. Choice Number Oparation")   
        print("0. Exit")   
        
        choice = input("\n\nChoce a number : ")
        
        if(choice=="1"):
            string_operation()
        elif(choice=="2"):
            number_operation()
        elif(choice=="0"):
            print("Existing operations.....")
            break
        else:
            print("Invalid number")

main()