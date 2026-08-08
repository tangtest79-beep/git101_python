#x = 10
#y = 15

#print(x == y)   # ผลลัพธ์คือ f
#print(x != y)   # ผลลัพธ์คือ t 
#print(x > y)    # ผลลัพธ์คือ  f
#print(x < y)    # ผลลัพธ์คือ t
#print(x >= y)   #f
#print(x <= y)   #t

y = 13

print("1",12 < y) #t เพราะ อ้าปาก < ค่านั้นต้องมากกว่าอีกค่า ถึงจะเป็น t 
print("2",17 > y) #t
print("3",19 > y) #t
print("4",12 < y) #f
print("5",16 < y) #t
print("6",14 > y) #t
print("7",23 < y) #f
print("8",22 < y) #f
print("9",25 > y) #t
print("10",21 < y) #f