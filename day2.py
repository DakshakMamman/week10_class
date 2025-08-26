'''
names = ["Tom", "Mimi", "Jerry", "val"]
user_name=input("enter name\n")
'''
'''
for name in names:
	if user_name == names:
		print("Vip")
	else:
		print("Regular")

'''
'''
flag = False
for name in names:
	if user_name in names:
		flag= True
		break
if flag == True:
	print("VIP")
else:
	print("Regular")

	'''
#for...else in python
'''
for name in names:
	if user_name == name:
		print("VIP")
		break
else:
	print("Regular")
'''

'''
 
numbers = [500,12, 75, 150, 180, 145, 525, 50]

for num in numbers:
    if num > 500:
        break
    if num > 150:
        continue
    if num % 5 == 0:
        print(num)

'''


'''
#Print the reverse version of variable numbers=====
count = len(numbers)-1
for _ in range(len(numbers)):
	print(numbers[count])
	count -=1

'''
'''
#printing thr maximun or largest number in the variable numbers
max_num = numbers[0]
for num in numbers:
	if num > max_num:
		max_num = num
print( max_num)

'''

'''

container = []
for bio in range(3): 
    student_name = input("Enter name: ")
    student_gender = input("Enter gender (F/M): ")
    student_score = float(input("Enter score: "))
    
    student1 = {
        "name": student_name,
        "gender": student_gender,
        "score": student_score
    }
    
    container.append(student1)

print(container)

'''

'''
orders = [
   {"order_id": 101, "customer": "John", "items": 3, "total_price": 75},
   {"order_id": 102, "customer": "Mary", "items": 10, "total_price": 180},
   {"order_id": 103, "customer": "Alex", "items": 2, "total_price": 50},
  {"order_id": 104, "customer": "Grace", "items": 15, "total_price": 600},
  {"order_id": 105, "customer": "Paul", "items": 5, "total_price": 145}
  ]

for order in orders:
    if order["total_price"] > 500:
        break

    if 140 <= order["total_price"]<= 200:
        continue

    if order["items"] >= 5:
        print(order["customer"], order["total_price"])i
'''



posts = [
	{"post":"welcome to Blockfuse labs"},
	{"post": "this is Blockfuse"},
	{"post": "we are in blockfuse lab"}
]



for post in posts:
	if post["post"] == "welcome to Blockfuse labs":
		print(post)
		break
else:
	print("invalid word")
  


posts = [
  	{"id":1, "post": "welcome to Blockfuse"},
	{"id":2, "post": "welcome to axiah hub"}
]
'''
user = 1
company_post = None
for post in post:
	if post["id"]==1:
		company_post = user
		  break
	if company_post != None:
		print(company_post)
	else:
		print("invalid")
'''

post_id = int(input("post_id"))
user_post = None
for post in posts:
	if post["id"] == post_id:
		user_post = post
		print(user_post)
		break
else:
	print("invalid post")


