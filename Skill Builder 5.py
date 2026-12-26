# Ask user for their age and store it as an integer in a variable
age = int(input("Enter your age:"))

# Determine the price of the tickets based on the age of the user
if age >= 12: # If the user is 12 or older, the price of the tickets is $15.00
    print("The price of the tickets is $15.00 ")
elif 1 <= age <= 12: # If the user is between 1 and 12 years old, the price of the tickets is $8.00
    print("The price of the tickets is $8.00 ")
else: # If the user is less than 1 year old or enters a negative number, print an error message
    print("You have entered an invalid age. Please enter a valid age.")
