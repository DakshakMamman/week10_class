'''
import random
count = 5
secret_number =random.randint(1,10)
i =1

while i <= count:
	user_guess =int(input("user_guess\n>>"))
	if user_guess > secret_number:
		print("guess is greater than secret number")
	elif user_guess < secret_number:
		print("guess is less than secret number")
	else:
		print("correct")
		break




#import time
percent = 100:
phone_percent = 0

while phone_percent <=100
	print(phone_percent)
	charge = int(input("add opercent"))
	phone_percent += charge
	time.sleep(4)
	print(phone_percent)





name = ['Tom', 'Jerry', 'Mimi', 'val']
count = 0
list_len = len("names")-1

while count <= list_len:
	print(names[count])
	count +=1

'''
#using while printing number from i, 100 but do not print even number
'''
i = 1
while i <= 100:
    if i % 2 != 0: 
        print(i)
    i += 1



count =1
while count <= 5:
	if count % 2 == 0:
		count +=1
		continue
	else:
		print(count)
		count +=1


count = 1
while count <= 5:
	print(count)
	count +=2

	'''

'''
students = {
    "john": 60,
    "Mini": 50,
    "Sarah": 30
}

records = list(students.items())
i = 0

while i < len(records):
    name, score = records[i]
    print(f"{name}, {score}")
    i += 1



count = 0
student_len = len(students)
student_len = 3
while count<3:
	key = students[count]
	value = student[key]


'''

'''
code = "*555#"
count = 3
i = 1

while i <= count:
    user = input("Enter the code: ")
    if user == code:
        print("""
        1. Buy airtime
        2. Buy data
        3. Borrow
        4. Check Balance
        5. Exit
        6. Customer Care
        """)
        
        choice = input("Select an option (1-6): ")

        if choice == "1":
            print("You selected: Buy airtime")
        elif choice == "2":
            print("You selected: Buy data")
        elif choice == "3":
            print("You selected: Borrow")
        elif choice == "4":
            print("You selected: Check Balance")
        elif choice == "5":
            print("You selected: Exit")
        elif choice == "6":
            print("You selected: Customer Care")
        else:
            print("Invalid option, please select 1-6")
        break

    else:
        print("invalid code")
    i += 1
'''

code = "*555#"
balance = 1000
airtime_price = 100
data_price = 200
i = 1
count = 3

while i <= count:
    user = input("Enter the code: ")
    
    if user == code:
        while True:
            print(f"\nYour Balance: ₦{balance}")
            print("""
            1. Buy airtime
            2. Buy data
            3. Borrow
            4. Check Balance
            6. Exit
            """)
            
            choice = input("Select an option: ")
            
            if choice == "1":
                number = input("Enter phone number to recharge: ")
                balance -= airtime_price
                print(f"Airtime of ₦{airtime_price} sent to {number}. New balance: ₦{balance}")
            
            elif choice == "2":
                number = input("Enter phone number for data purchase: ")
                balance -= data_price
                print(f"Data worth ₦{data_price} sent to {number}. New balance: ₦{balance}")
            
            elif choice == "3":
                print("""
                1. Borrow Airtime
                2. Borrow Data
                """)
                borrow_choice = input("Select: ")
                number = input("Enter phone number: ")
                if borrow_choice == "1":
                    balance += airtime_price
                    print(f"Airtime worth ₦{airtime_price} borrowed for {number}. New balance: ₦{balance}")
                elif borrow_choice == "2":
                    balance += data_price
                    print(f"Data worth ₦{data_price} borrowed for {number}. New balance: ₦{balance}")
            
            elif choice == "4":
                print(f"Your current balance is ₦{balance}")
            
            elif choice == "6":
                print("Thank you for using our service.")
                break
            
            else:
                print("Invalid selection.")
        break
    else:
        print("Invalid code.")
    i += 1

                  
     
