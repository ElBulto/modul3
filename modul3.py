Height = float(input("hur lång är du? "))
if Height >= 140:
    print("du får åka ")
elif Height <= 140:
    print("du får inte åka månster ")

try:
    name = input("vad hetter du? ")
    age = int(input("hur gammal är du? "))
    print("Hej", name ,"som är", age,"år gammal, välkommen")

except:
    print("Du måste skriva en sifta som ålder")

try:
    weight = float(input("Vad är din vikt i kg? "))
    Height = float(input("Hur lång är du i cm? "))

    Bmi = weight / (Height ** 2)
    print("du har", Bmi , "Bmi")
except:
    print("Du måste skriva sifror på din längd och vikt")

try:
    age = int(input("Hur gammal är du nu igen? "))
    Weeks_Lived = age * 52
    print("Du har levt i ungifär", Weeks_Lived, "veckor")
except: 
    print("Du måste skriva din ålder i sifror")

try:
    kg = int(input("Hur mycket vägde du nu igen i kg? "))
    lbs = kg * 2.20462
    print("Du väger ungifär", lbs ,"lbs")
except:
    print("Du måste skriva din vikt i sifror och inte bokstäver")