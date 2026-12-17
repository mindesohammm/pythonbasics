age1=int(input("Enter your current age in rounded years: ")) 

years_left= 90-age1
days_left= years_left*365
months_left= years_left//12
weeks_left= years_left*52

print(f"You have {days_left} days, {weeks_left} weeks and {months_left} months")
