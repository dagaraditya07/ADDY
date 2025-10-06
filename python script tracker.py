# Aditya Dagar, 081
# DAILY CALORIE TRACKER
print("Welcome!")
print("This is a calorie tracker which will help you to track up your total calorie intake")  
Meals=[]
Calories=[]
num=int(input("enter no. of meals you had:"))    
for i in range(1,num+1):
    Mname=input("enter meal name:")
    HowMcal=int(input("enter calories meal have:"))
    Meals.append(Mname)
    Calories.append(HowMcal)
print(Meals)
print(Calories)
totalcal=sum(Calories)
print("total calories consumed:",totalcal)
dailylimit=int(input("enter daily calorie limit:"))
if totalcal>dailylimit:
    print("WARNING!!! you had exceeded your daily calorie limit")
else:
    print("CONGRATS!!! you are within your daily calorie intake")
avgcal=totalcal/num
print("average calorie intake:",avgcal)

#food calorie review table 
print("MEAL\t\tCALORIES\tREVIEW")
print('-'*35)

#now loop for both 
for i,j in zip(Meals,Calories):
    if j>1000:
        print(f'{i}\t\t{j}\t\tNot Healthy')
    else:
        print(f'{i}\t\t{j}\t\thealthy')