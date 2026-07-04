numbers = [12, 45, 7, 89, 34] 
sonlar = numbers[0]  

for num in numbers:
    if num > sonlar:
        sonlar = num

print("Eng katta element:", sonlar)