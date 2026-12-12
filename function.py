put1= int(input("Enter The Age :"))
put2=int(input("Enter The Income :"))
def check(age,income):
    if age>=40 and income>=500000:
        print(f"Your Age is {age} and Your Income is {income} You are Eligible for the Loan ::")
    else:
        print(f"Your Age is {age} and Your Income is  You are Not Eligible for the Loan ::")
        check(put1,put2)


check(put1,put2)  

    