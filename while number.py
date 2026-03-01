number = 1

while number <= 20:
    
    if number % 3 == 0 and number % 5 == 0:
        number += 1
        continue   
    
    if number % 3 == 0:
        print(f"{number}: Fizz")
    elif number % 5 == 0:
        print(f"{number}: Buzz")
    else:
        print(number)
    
    number += 1