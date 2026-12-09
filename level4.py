#1
numbers=[10, 15, 22, 7, 8, 9 ]
even=[]
odd=[]
for i in numbers:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("Even numbers:", even)
print("Odd numbers:", odd)    
#2
list=[1, 2, 3, 4, 5]
list1=[]
for i in range(len(list)-1, -1, -1):
    list1.append(list[i])
print("Reversed list:", list1)
#3
python_club = ["Asha", "Ravi", "Meena", "Karan"]
ai_club = ["Meena", "Divya", "Ravi"]
common = []
for student in python_club:
    if student in ai_club:
        common.append(student)
print("Students in both clubs:", common)
#4
roll_no=[101, 105, 102, 105, 103, 101]
unique_roll_no=[]
for roll in roll_no:
    if roll not in unique_roll_no:
        unique_roll_no.append(roll)
print("Unique roll numbers:", unique_roll_no)
#5
numbers = [4, 1, 2, 1, 2]
for i in numbers:
    if numbers.count(i)==1:
        print("Unique number:", i)
#6
scores = [45, 88, 67, 90, 82]
highest = float('-inf')
second_highest = float('-inf')
for num in scores:
    if num > highest:
        second_highest = highest
        highest = num
    elif num > second_highest and num != highest:
        second_highest = num
print("Second highest score:", second_highest)