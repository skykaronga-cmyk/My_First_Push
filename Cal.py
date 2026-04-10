# bmi calculator using a for loop

while True:

   weight = float(input("enter your weight(kg): "))
   height = float(input("enter your height (m): "))

   bmi= weight/(height ** 2)  
   print("your bmi is:",round (bmi))

# Range
   if bmi <18.5:
      print("underweight")
   elif bmi <25:
      print("normal")
   elif bmi <30:
      print("overweight")
   else:
      print("obese")


