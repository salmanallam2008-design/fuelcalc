Type_of_fuel = input("chose fuel type fuel95 or fuel91 or Diesel :")
Distance = eval(input("enter the distance in km :"))
if Type_of_fuel == "fuel95" or Type_of_duel == "fuel91":
    if Distance > 500:
        print("high consumption")
    elif Distance >= 400:
        print("moderate consumption")
    else:
        print("low consumption")
else:
    if Distance > 600:
        print("high consumption Diesel")
    elif Distance >= 400:
        print("moderate consumption Diesel")
    else:
        print("low consumption Diesel")

if Type_of_fuel == "fuel95":
    total = 2.33 * (Distance / 12)
elif Type_of_fuel == "fuel91":
    total = 2.18 * (Distance / 12)
else:
    total = 1.79 * (Distance / 12)

print("total price =", total, "SAR")
