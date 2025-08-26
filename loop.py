'''
user = input("Enter name: ").lower()
vip = ["tom", "jerry"] 

if user in vip:
    print("You are a VIP")
else:
    print("You are not a VIP")
'''

number = [10,12,3,4,50,67,7]
max_number= number[0]
for num in number:
	if num > max_number:
		max_number = num
		print(num)


students = {
       "S001": {"name": "John Doe", "age": 20, "score": 85},
       "S002": {"name": "Jane Smith", "age": 19, "score": 92},
       "S003": {"name": "Michael Brown", "age": 21, "score": 78},
       "S004": {"name": "Emily Davis", "age": 22, "score": 88},
       "S005": {"name": "Daniel Johnson", "age": 20, "score": 95},
       "S006": {"name": "Sarah Wilson", "age": 18, "score": 81},
       "S007": {"name": "David Lee", "age": 23, "score": 76},
      }
user_name = input("enter name").lower()
user = int(input("enter age"))
for student in students.values():
	if user == student["age"]:
		print(student)
		break
	else:
		print("Detail not found")
		break
