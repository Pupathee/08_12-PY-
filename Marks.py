marks = []
n = int(input("Enter how many marks: "))
for i in range(n):
    mark = int(input("Enter mark: "))
    marks.append(mark)
print("\nWhole List:", marks)
print("First Mark:", marks[0])
print("Last Mark:", marks[-1])
print("Number of Marks:", len(marks))

