English = int(input("Enter your english marks: "))
Maths = int(input("Enter your maths marks: "))
Science = int(input("Enter you science marks: "))
Total=English+Maths+Science
Average=Total/3
Percentage= (Total/300)*100
print(f"{Total}")
print(f"{Average:.1f}")
print(f"{Percentage:.1f}%")
