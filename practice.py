#This is my first file in my new git repository
#All of this code is written by me
#This is intended as practice and dificulty will increase incrementally
print("Hello, World!")

#General stuff:
#Look towards the bottom right corner to make sure we are using python
#There are many built in langugaes in this editor, so make sure you're in the right one

print("My name is John Doe.")

#Basic math operations
addition = 2+2
print(addition)

multiplication = 5*5
print(multiplication)

subtraction = 10-5
print(subtraction)

division = 10/2
print(division)

#loop indexing from 1
for x in range(1, 11):
    print(x)

#loop indexing from 0
for x in range(10):
    print(x)

#lists and indexing 
numbers = [10,20,30,40,50]
print(numbers[0])
print(numbers[1])
print(numbers[2])
numbers.append(60)
numbers.remove(40)

#while loop
f = 10
while f>0:
    f -= 1
    print(f)

#mod numbers and conditional statements
age = 23%3
if age <= 2:
    print("young")

elif age > 4:
    print("old")

else:
    print("neither")

#dictionaries
student = {
    "name": "Matteo",
    "age": 20,
    "GPA": 3.51
}

print(student["name"])
student["major"] = "Math"
print(student)

#Basic functions
def program():

    even_count = 0
    for x in range(1, 21):
        if x%2 > 0:
            print(x, "- odd")
        else:
            print(x, "-even")
            even_count += 1
    print(even_count)

program()

#Intermediate functions
def program1():
    numbers = [4,7,12,15,20,23,30]
    totals = 0
    for x in range(len(numbers)):
        print(numbers[x])
        totals += numbers[x]
    print(totals)
    average = totals / len(numbers)
    print(average)

program1()

#Applied functions 
def revfunction():
    revenue = [120, 145, 98, 175, 160, 110, 190, 205]
    good_quarter = 0
    total_rev = 0

    for x in revenue:
        print(x)
        total_rev += x
        if x > 150:
            good_quarter +=1

    print("Total revenue was: ", total_rev)
    print("Average revenue: ", total_rev/len(revenue))
    print("Max revenue was: ", max(revenue))
    print("Quarters that had more than 150 in revenue: ", good_quarter)

revfunction()

#Applied functions using a parameter
def finfunction(company):

    print(company["name"])
    ebitda_margin = company["ebitda"]/company["revenue"]
    print("Ebitda margin: ", ebitda_margin)
    income_margin = company["net_income"]/company["revenue"]
    print("Income margin: ", income_margin)
    debt_to_ebitda = company["debt"]/company["ebitda"]
    print("Debt to ebitda: ", debt_to_ebitda)
    if debt_to_ebitda > 2:
        print("Significant Debt/EBITDA")
    else:
        print("insignificant Debt/EBITDA")

company = {
    "name": "Apple",
    "revenue": 400,
    "ebitda": 120,
    "net_income": 95,
    "debt": 200}

finfunction(company)

#Multiple parameters and multiple functions using returns 
def calculate_margin(company):
    return company["ebitda"]/company["revenue"]

def calculate_leverage(company):
    return company["debt"]/company["ebitda"]

def analyze_company(company):
    margin = calculate_margin(company)
    leverage = calculate_leverage(company)
    print("Margin is: ", margin, "Leverage is: ", leverage)

apple = {
    "name": "Apple",
    "revenue": 400,
    "ebitda": 120,
    "debt": 200
}

microsoft = {
    "name": "Microsoft",
    "revenue": 250,
    "ebitda": 100,
    "debt": 150
}

analyze_company(apple)
analyze_company(microsoft)

#With the same functions, take a list of companies and pass it through a loop
companies = [
    {"name": "Apple", "revenue": 400, "ebitda": 120, "debt": 200},
    {"name": "Microsoft", "revenue": 250, "ebitda": 100, "debt": 150},
    {"name": "Amazon", "revenue": 500, "ebitda": 80, "debt": 300},
    {"name": "Google", "revenue": 350, "ebitda": 140, "debt": 100},
    {"name": "Meta", "revenue": 200, "ebitda": 90, "debt": 50}
]

for x in companies:
    print(x["name"])
    analyze_company(x)

#While loops as debt repayment
debt = 1000
count = 0
while debt >1:
    if debt > 150:
        debt -= 150
        count += 1
    else:
        debt -= debt
        count += 1
    print("Remaining debt is: ", debt)

print("Debt took ", count, "years to pay off")

#Financial data filtering
companies = [
    {"name": "Apple", "revenue": 400, "ebitda": 120, "debt": 200},
    {"name": "Microsoft", "revenue": 250, "ebitda": 100, "debt": 150},
    {"name": "Amazon", "revenue": 500, "ebitda": 80, "debt": 300},
    {"name": "Google", "revenue": 350, "ebitda": 140, "debt": 100},
    {"name": "Meta", "revenue": 200, "ebitda": 90, "debt": 50}
]

