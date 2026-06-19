#Employee salary analysis
employee ={
    "Ram" : 25000,
    "Kumar" : 30000,
    "Priya" : 28000
}

for key,value in employee.items():
    if value in range(29000,40000):
        print("Highest Salary :",key ,"-",value)
    elif value in range(26000,29000):
        print("Average Salary:",key,"-",value)
    elif value in range(20000,26000):
        print("Lowest Salary:",key,"-",value)