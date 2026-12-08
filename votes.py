votes=['A', 'B', 'A', 'C', 'A', 'B']
print("Votes for A:", votes.count('A'))
num=[4, 2, 4, 7, 4]
index=[]
for i in range(len(num)):
    if num[i]==4:
        index.append(i)
print("all occurrence of 4 is at index:", index)