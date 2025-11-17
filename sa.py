#1
son1=int(input("1chi sonni kirit: "))
try:
    son2=int(input("2chi sonni kirit: "))
except(ValueError):
    print("3 chi sonni kiriting")
finally:
    print("amaliyot yakullandi:")

#2
try:
    print(son1/0)
except(ZeroDivisionError):
    print("sonni 0 ga bo'lib bo'lmaydi: ")
finally:
    print("amaliyot yakunlandi")

#3
try:
    list1=[1,2,3,4,5,6,7,8,9]
    print(list1[9])
except(SyntaxError):
    print("indexda xato qildin")
finally:
    print("amaliyot yakunlandi")

#4
try:
    sa=open("otabek txt","r")
except(IndentationError):
    print("xato yozgansan")
    sa.close()
finally:
    print("amaliyot yakunlandi")

#5
try:
    matn="salom otabek salom"
    print(matn+2012)
except(TypeError):
    print("xato qildin")
finally:
    print("amaliyot yakunlandi")