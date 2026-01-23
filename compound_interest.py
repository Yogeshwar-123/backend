principle=0
rate=0
time=0
while principle <= 0:
    principle=int(input("Enter the principle value:"))
    if principle <=0:
        print("The principle value is not valid:")
while rate <= 0:
    rate=int(input("Enter the rate of interest:"))
    if rate <= 0:
        print("The rate value is not valid:")
while time <= 0:
    time =int(input("Enter time in years:"))
    if time<=0:
        print("The time is not valid:")
total=principle*pow((1+rate/100),time)
print(f"The compound interest is ${total}")