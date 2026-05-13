print("Enter Marks Obtained in All subjects : ")
math = int(input("Maths : "))
english = int(input("English : "))
science = int(input("Science : "))
social = int(input("Social : "))
hindi = int(input("Hindi : "))

sum = math+english+science+social+hindi
print("sum =",sum)

perc =(sum/500)*100
print("Percentage Mark =")
print(perc, end="%")
