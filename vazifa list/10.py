sonlar = [5, 10, 15, 20, 25] 
search_num = int(input("Qidiriladigan sonni kiriting: "))

found = False  

for num in sonlar: 
    if num == search_num: 
        found = True
        break 

if found:
    print("Son listda mavjud.")
else:
    print("Son listda mavjud emas.")