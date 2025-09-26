son1=int(input("Sonni kiriting:"))

if son1>0:
    print("U musbat son")
elif son1 == 0:
    print("0 ga teng")
else:
    print("U manfiy son")

yosh=int(input("Yoshingiz nechida?"))
if yosh==18:
    print("Siz yoshiz 18 da")
else:
    print("Siz yoshiz 18 dan kichik ")

son2=int(input("1-Sonni kiriting:"))
son3=int(input("2-Sonni kiriting:"))
if son2>son3:
    print("Eng katta son son2")
elif son3>son2:
    print("Eng katta son son3")
else:
    print("Sonlar teng")

baho=int(input("Baho kiriting:"))
if baho==5:
    print("A'lo")
elif baho==4:
    print("Yaxshi")
elif baho==3:
    print("Qoniqarli")
else:
    print("Qo'niqarsiz")

login=input("Login kiriting:")
parol=int(input("Parol kiriting:"))
if login=="Xaydarov Sardor":
    print("Xush kelibsiz")
elif parol==12345:
    print("Xush kelibsiz")
else:
    print("Login yoki parol xato")