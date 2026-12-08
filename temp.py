temp=[31, 29, 34, 36, 30]
high=temp[0]
low=temp[0]
for i in temp:
    if i>high:
        high=i
    if i<low:
        low=i
print("Highest temperature:", high)
print("Lowest temperature:", low)