# -*- coding: utf-8 -*-
"""
Created on Tue Nov  4 08:52:10 2025

@author: User
"""

def salom():
    """Boy otaga salom beruvchi funksiya"""
    print("Assalomu alaykum boy ota")

def yil(ism,yosh):
    """Yoshni xisoblovchi funksiya"""
    print(f"{ism} siz {2025-yosh}-yilda tug'ilgansiz.")


def kvadrat(son):
    """Berilgan sonning kvadrati va 
    kubini chiqaruvchi funksiya """
    print(f"{son} ning kvadrati {(son**2)} ga kubi {(son**3)} ga teng")


def juft(son):
    """Sonning juft ekanligini tekshiruvchi funksiya"""
    if son%2 == 1:
        print("Kiritilgan son toq son")
    else:
        print("Kiritilgan son juft son")


def katta(son1, son2):
    """Sonlarni taqqoslovchi funksiya"""
    if son1>son2:
        print(f"{son1} > {son2}")
    elif son1==son2:
        print(f"{son1} = {son2}")
    else :
        print(f"{son1} < {son2}")

def daraja (x,y=2):
    """x ni y darajaga oshiruvchi funksiya"""
    print(f"{x} ning {y} darajasi {(x**y)} ga teng")


def qoldiqsiz(son):
    """sonni 2 dan 10 gacha bo'lgan sonlarga qoldiqsiz bo'linishini tekshiruvchi funksiya"""
    for n in range(2,11):
        if son%n == 0:
            print(f"{son} {n} ga qoldiqsiz bo'linadi")
            
    
    
    
salom()
ism = input("Ismingizni kiriting:")
yosh = int(input("Yoshingizni kiriting:"))
yil(ism, yosh)
son = int(input("Ixtiyoriy son kiriting:"))
juft(son)


son1 = int(input("Birinchi sonni kiriting:"))
son2 = int(input("Ikkinchi sonni kiriting:"))
katta(son1, son2)

while True:
    son1 = int(input("Birinchi sonni kiriting:"))
    son2 = int(input("Ikkinchi sonni kiriting:"))
    katta(son1, son2)
    javob = input("Yana foydalanasizmi Xa/Yoq:")
    if javob.lower() == 'xa':
        continue
    else:
        break



daraja(10, 3)
daraja(y=3, x=15)
daraja(10)

qoldiqsiz(70)


