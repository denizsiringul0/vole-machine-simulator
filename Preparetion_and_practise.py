"""
#First Homework
a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
c=int(input("Enter the third number:"))

multiply=a*b*c

print("Your new number: ",multiply )

"""
#Second Homework
"""
weight=int(input("Enter your weight:(kg)"))
height=int(input("Enter your height(cm)"))

bki=weight/((height/100)*(height/100))
print("Your body-mass index is: ",bki)
"""
#Third Homework
"""
a=int(input("a:"))
b=int(input("b:"))
c=int(input("c:"))
delta=b**2- 4* a * c
x1=(-b-delta**0.5)/2*a
x2=(-b+delta**0.5)/2*a
print("Birinci Kok: {}\nIkinci Kok: {}\n".format(x1,x2))

"""
#Fourth Homework
"""
bellek_degiskeni=256
baslangic_dosyasi="ornek.txt"

print(f"Bellek boyutu {bellek_degiskeni},dosya: {baslangic_dosyasi}")

"""
#Fifth Homework
"""
adres = 254
durum = "OK"

if adres >= 254 and durum == "OK":
    print("Bellek sonuna yaklaşıldı")
else:
    print("Normal")

"""
#Sixth Homework
"""
bellek = [0] * 256
adres = int("0A", 16)
bellek[adres] = int("1F", 16)

print(f"Adres: {adres:02X}, Deger: {bellek[adres]:02X}")

"""