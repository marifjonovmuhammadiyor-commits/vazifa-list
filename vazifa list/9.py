sonlar = [10, 20, 30, 40, 50] 
delete_num = int(input("O'chirish uchun son kiriting: "))

new_list = []

for num in sonlar:
    if num != delete_num: 
        new_list.append(num)

print("Yangilangan list:", new_list)