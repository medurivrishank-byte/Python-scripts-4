print("Enter the marks obtained in 4 subjects")
math=int(input("Math: "))
english=int(input("english: "))
science=int(input("science: "))
social=int(input("social: "))
sum=math+english+science+social
percentage=(sum/400)*100
print(f"the sum of all four subjects is {sum}")
print(f"the percentage is {percentage}")