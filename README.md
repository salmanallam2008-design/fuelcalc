# fuelcalc

برنامج بسيط لحساب استهلاك الوقود والتكلفة التقديرية حسب المسافة.

```python
fuel_type = input("Enter fuel type (fuel95, fuel91, Diesel): ").strip()
distance = float(input("Enter distance in km: "))

if fuel_type == "fuel95":
    consumption_rate = 12
    price_per_liter = 2.33
    if distance > 500:
        print("high consumption")
    elif distance >= 400:
        print("moderate consumption")
    else:
        print("low consumption")

elif fuel_type == "fuel91":
    consumption_rate = 12
    price_per_liter = 2.18
    if distance > 500:
        print("high consumption")
    elif distance >= 400:
        print("moderate consumption")
    else:
        print("low consumption")

elif fuel_type == "Diesel":
    consumption_rate = 15
    price_per_liter = 1.79
    if distance > 600:
        print("high consumption Diesel")
    elif distance >= 400:
        print("moderate consumption Diesel")
    else:
        print("low consumption Diesel")

else:
    print("Invalid fuel type")
    raise SystemExit

total_price = price_per_liter * (distance / consumption_rate)
print(f"Total price: {total_price:.2f} SAR")
```
