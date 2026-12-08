marks=[78, 45, 90, 33, 67, 82]
count=0
for i in marks:
    if i>=60:
        count+=1
print("Number of students who passed:", count)
roll_no=[101, 105, 102, 108, 103]
n=int(input("Enter roll number to search: "))
for i in roll_no:
    if i==n:
        print("Roll number found in position", roll_no.index(i))
        break
else:
    print("Roll number not found.")