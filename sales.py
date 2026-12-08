daily_sales=[1200, 850, 920, 1500 ,700]
total=0
for i in range(len(daily_sales)):
    total += daily_sales[i]
print("Total Sales:", total)
average=total/len(daily_sales)
print("Average Sales:", average)