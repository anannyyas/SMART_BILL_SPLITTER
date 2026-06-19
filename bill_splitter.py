total_amount= 0

no_of_peop=int(input("Enter number of people to split the between in:"))

appetizer=float(input("Enter the total amount for appetizers:"))
main_course=float(input("Enter total amount for main course:"))
desserts=float(input("Enter the total amount for desserts:"))
drinks=float(input("Enter the total amount for drinks:"))

total_amount+= appetizer + main_course + desserts + drinks
print("Total amount spent on the food is:", total_amount)

tip=0
a=input("Do you want to us calculate the tip amount? (YES/ NO):",)
a=a.upper()
if a== "YES":
    tip= total_amount*0.25
    print("The tip amount should be (Total amount*0.25):", tip)
    total_amount+=tip
else:
    tip=float(input("Enter the tip amount, if given:"))
    total_amount+=tip

print("Total amount including the tip is:", total_amount)

#----------------------------------------------------------------------

each_pay= total_amount/no_of_peop
each_pay1=round(each_pay,2)
print("Amount splitted./nEach person has to pay:", each_pay1)
              
    
    
