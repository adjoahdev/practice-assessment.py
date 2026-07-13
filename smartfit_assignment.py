#Ask the user to enter their age
age = int(input("Enter your age: "))
#Q1 - Fitness Program Recommendation
if age < 18:
    print("You are eligible for the Teen Fitness Program.")
elif age <= 40:
    print("You are eligible for the Regular Fitness Program.")  
else:
    print("You are eligible for the Senior Wellness Program.")   

#   this is for an assignment for fitness program.
#       Question 2
    Age =int(input("Enter your age:"))
medical = input("Do you have a medical condition? (Yes or No):")
if medical =="yes":
    if age >= 40:
       print("Medical cleareance required before joining.") 
    else:
         print("You can proceed with registration.")      
elif medical =="no":
               print("You can proceed with registration.")
else:
    print("Invalid input. Please enter 'yes'or 'no'.")

#Question 3
age =int(input("Enter your age:"))
medical = input("Do you have a medical condition? (Yes or No):")

membership =input("Choose your membership(Basic or Premium): ")
if membership =="Basic":
    training =input("Do you want personal training?(yes or no):")
    if training =="yes":
     print("Basic plan with personal training ")
    else:
       print("Basic plan: $30 per month") 
    print("Consider upgrading to Premium for more benefits!")
elif membership == "Premium":
   print("Premium plan: $60 per month.")  
if age <30:
    print("You qualify for a youth discount! 10% off your plan.")
if medical =="yes":
    print("We recommend a free consultation before starting.")

else:
    print("Invalid membership type.")




