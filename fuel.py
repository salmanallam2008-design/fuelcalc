fuel = input("Enter fuel type (fuel95, fuel91, Diesel): ")
distance = float(input("Enter distance in km: "))

if distance <= 0:
    print("خطأ: المسافة يجب أن تكون موجبة")
elif fuel == "fuel95" or fuel == "fuel91":
    if distance > 500:
        print("high consumption")
    elif distance >= 400:
        print("moderate consumption")
    else:
        print("low consumption")

    if fuel == "fuel95":
        total = 2.33 * (distance / 12)
    else:
        total = 2.18 * (distance / 12)

    print("السعر الإجمالي:", round(total, 2), "SAR")

elif fuel == "Diesel":
    if distance > 600:
        print("high consumption Diesel")
    elif distance >= 400:
        print("moderate consumption Diesel")
    else:
        print("low consumption Diesel")

    total = 1.79 * (distance / 15)
    print("السعر الإجمالي:", round(total, 2), "SAR")

else:
    print("نوع الوقود غير صحيح")
