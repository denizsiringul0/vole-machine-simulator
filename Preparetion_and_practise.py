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

#Seventh Homework
"""
regs=[0,0,0,0]
regs[0]=12
regs[1]=8
regs[2]= regs[0]+regs[1]
regs[3]=regs[1]*regs[2]

print(regs)

"""

#Eighth Homework
"""
if pc==0:
    print("Baslangic")
else:
    print("Devam")

"""

#Nineth Homework
"""
i=0
while i<4:
    print(" Adim: ",i)
    i+=1
"""

#Tenth Homework
"""
def double():
    a=int(input("Enter a number:" ))
    return 2*a
print(double())
"""

#Eleventh Homework
"""
sayi=int("FF", 16)
print(sayi)

print(f"{10:02X}")
"""

#Twelfth Homework
"""
komut="B31C"
opcode=int(komut[0],16)
adress=int(komut[2:4],16)

print(opcode)
print(adress)
"""

#Thirteenth Homework
"""
a=0b1010
b=0b1100

print(bin(a&b))
print(bin(a|b))
print(bin(a^b))
"""

#Fourteenth Homework
"""
def to_signed8(val):
    if val<128:
        return val
    else:
        return val-256

val=int(input("Bir değer giriniz: "))
print(to_signed8(val))
"""
#Fifteenth Homework
"""
def hex_digit_to_int(ch):
    key = ch.upper()
    hex_dict={
        "0":0,
        "1":1,
        "2":2,
        "3":3,
        "4":4,
        "5":5,
        "6":6,
        "7":7,
        "8":8,
        "9":9,
        "A":10,
        "B":11,
        "C":12,
        "D":13,
        "E":14,
        "F":15}
    return hex_dict[key]
"""
#Sixteenth Homework
"""    
regs=[0]*16
regs[0]=10
regs[1]=5
regs[2]=regs[0]+regs[1]
print(regs)

"""
#seventeenth Homework
"""    
val=0b01011010
print(f"{(val>>2) & 0xFF:08b}")
print(f"{(val<<2) & 0xFF:08b}")


"""
#Eighteenth Homework
"""    
def rotate_right(val,n):
    n=n%8
    turning=(val>>n) & 0xFF
    addingfromleft=val<<(8-n) & 0xFF
    return (turning | addingfromleft) & 0xFF
    

n=int(input("Enter an n value:"))
value=0b10000001
newbinary=rotate_right(value,n)
print(f"{newbinary:08b}")

"""
#Nineteenth Homework
"""
instr = "2A3F"
opcode = int(instr[0], 16)
r = int(instr[1], 16)
xy = int(instr[2:], 16)
print(opcode, r, xy)
#
mem = [0] * 256
regs = [0] * 16
mem[0x3F] = 0x5A
regs[0xA] = mem[xy]
print(f"{regs[0xA]:02X}")
"""
#20th Homework
"""
regs[t] = regs[s]
#
regs[r] = (regs[s] + regs[t]) & 0xFF
#
regs[r] = (regs[s] | regs[t]) & 0xFF
#
regs[r] = (regs[s] & regs[t]) & 0xFF
#
regs[r] = (regs[s] ^ regs[t]) & 0xFF
#
regs[r] = rotate_right_8(regs[r], x)
"""
