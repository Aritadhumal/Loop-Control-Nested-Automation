school_data = [
    ["Alice", 85, 92, 78],
    ["Bob", 72, 68, 81],
    ["Charlie", 95, 88, 91],
    ["Diana", 63, 59, 67],
    ["Eve", 88, 91, 85]
]

for student in school_data:   
    name = student[0]
    total = 0
    
    for marks in student[1:]:  
        total += marks
    
    average = total / 3
    
    if average < 70:
        continue   
    
    print(f"{name}: Average = {average} - PASS")