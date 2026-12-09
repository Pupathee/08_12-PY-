#1
queue=["Ravi", "Meena", "Karan"]
queue.append("Asha")
queue.insert(0,"Divya")
served=queue.pop(0)
queue.remove("Meena")
print("served:", served)
print("still waiting:", queue)
#2
readings=[12, -5, 8, -1, 20]
for i in readings:
    if i<0:
        readings[readings.index(i)]=0
print("Updated readings:", readings)
#3
sides=[1,2,3,4,5]
areas=[]
for i in sides:
    areas.append(i*i)
print("Sides:", sides)
print("Areas:", areas)