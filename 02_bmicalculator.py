height= input("Enter the height (in m): ")
weight= input("Enter the weight (in kgs): ")

weight= int(weight)
height= float(height)

bmi= round((weight/(height**2)))
print("The body Body mass index of the person is: ", bmi)