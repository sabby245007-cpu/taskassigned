#Qno1 
seen_numbers = []
while True:
    num = int(input("Enter a number:"))
    if num in seen_numbers:
        print("Duplicate number entered. Loop finished.")
        break
    seen_numbers.append(num)
    
#Qno2
n = int(input("Enter a positive integer: "))
factorial = 1
i = n

while i > 0:
    factorial *= i
    i -= 1

print(f"The factorial is: {factorial}")


#Qno3
n = int(input("Enter a number: "))
total_sum = 0
i = 1

while i <= n:
    total_sum += i
    i += 1

print(f"The total sum is: {total_sum}")


#Qno4
n = int(input("Enter a number: "))
total_sum = 0
i = 1

while i <= n:
    total_sum += i
    i += 1

print(f"The total sum is: {total_sum}")


#5
sentence = input("Enter a sentence: ").lower()
vowels = "aeiou"
v_count = 0
c_count = 0
i = 0

while i < len(sentence):
    char = sentence[i]
    if char.isalpha():
        if char in vowels:
            v_count += 1
        else:
            c_count += 1
    i += 1

print(f"Vowels: {v_count}, Consonants: {c_count}")


#6
sentence = input("Enter a sentence: ").lower()
vowels = "aeiou"
v_count = 0
c_count = 0
i = 0

while i < len(sentence):
    char = sentence[i]
    if char.isalpha():
        if char in vowels:
            v_count += 1
        else:
            c_count += 1
    i += 1

print(f"Vowels: {v_count}, Consonants: {c_count}")


#7
n = int(input("Enter a positive integer: "))

while n > 1:
    print(n, end=", ")
    if n % 2 == 0:
        n = n // 2
    else:
        n = n * 3 + 1
print(1)


#8
i = 65  
while i <= 90:
    print(chr(i), end=" ")
    i += 1
print()


#9
start = int(input("Enter starting integer: "))
end = int(input("Enter ending integer: "))

i = start
while i <= end:
    print(i, end=" ")
    i += 1
print()

#10
i = 49
while i >= 1:
    print(i, end=" ")
    i -= 2
print()


#11
i = 1
while i <= 100:
    if i % 7 == 0:
        print(i, end=" ")
    i += 1
print()


#12
total_sum = 0
while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    total_sum += num

print(f"Total sum: {total_sum}")


#13
while True:
    age = int(input("Enter your age: "))
    if 0 <= age <= 120:
        print("Valid age accepted.")
        break
    print("Invalid age")
    
    
#14
total_score = 0
count = 0

while True:
    score = float(input("Enter student score (-1 to end): "))
    if score == -1:
        break
    total_score += score
    count += 1

if count > 0:
    print(f"Average score: {total_score / count}")
else:
    print("No scores were entered.")
    
    
#15
attempts = 0
correct_password = "secret123"

while attempts < 3:
    pwd = input("Enter password: ")
    if pwd == correct_password:
        print("access granted")
        break
    attempts += 1
else:
    print("access denied")
    
#16
num = int(input("Enter an integer:"))
reversed_num = 0

while num > 0:
    remainder = num % 10
    reversed_num = (reversed_num * 10) + remainder
    num //= 10

print(f"Reversed integer: {reversed_num}")

#17
n = int(input("Enter the number of terms:"))
a, b = 0, 1
count = 0

while count < n:
    print(a, end=" ")
    a, b = b, a + b
    count += 1
print()


#18
text = input("Enter a string:")
vowels = "aeiouAEIOU"
new_text = ""
i = 0

while i < len(text):
    if text[i] not in vowels:
        new_text += text[i]
    i += 1

print(f"String with vowels removed: {new_text}")


#19
text = input("Enter a string:")
count = 0
i = 0

while i < len(text) - 1:
    if text[i:i+2] == "hi":
        count += 1
    i += 1

print(f"The substring 'hi' appears {count} times.")


#20
numbers = [12, 25, 7, 30, 18, 40, 55, 9]
i = 0

while i < len(numbers):
    if numbers[i] % 5 == 0:
        print(numbers[i], end=" ")
    i += 1
print()


#21
text = input("Enter a string: ")
result = ""
i = 0

while i < len(text):
    char = text[i]
    if char.islower():
        result += char.upper()
    elif char.isupper():
        result += char.lower()
    else:
        result += char
    i += 1

print(f"Converted string: {result}")


#22
i = 1
while i <= 2:
    j = 1
    while j <= 2:
        print(f'({i},{j})', end=' ')
        j += 1
    i += 1
    
    
#23
i = 1
while i <= 3:
    j = 1  
    while j <= 2:
        print('*', end='')
        j += 1 
    i += 1
    
    
#24
found = False
x = 1
while not found:
    if x * x > 20:
        found = True
    else:
        x += 1
print(x)


#25
total = 0
user_input = 0
while user_input != -1:
    user_input = int(input('enter:'))
    if user_input != -1:
        total += user_input
print(total)

#26
x = 10
while x < 5:
    x += 1
    print('loop')
print(x)

#27
x = 3
while x:
    print(x, end=' ')
    x -= 1
    
#28
a, b = 0, 1
while a < 10:
    print(a, end=' ')
    a, b = b, a + b
    
#29
def count_upper_lower(s):
    upper = 0
    lower = 0
    i = 0
    while i < len(s):
        if s[i].isupper():
            upper += 1
        elif s[i].islower():
            lower += 1
        i += 1
    print(f"No. of upper case characters: {upper}")
    print(f"No. of lower case characters: {lower}")

#30
while True:
    print("\n1. Add two numbers")
    print("2. Subtract two numbers")
    print("3. Multiply two numbers")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    
    if choice == '4':
        print("Goodbye!")
        break
    elif choice in ['1', '2', '3']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if choice == '1':
            print(f"Result: {num1 + num2}")
        elif choice == '2':
            print(f"Result: {num1 - num2}")
        elif choice == '3':
            print(f"Result: {num1 * num2}")
    else:
        print("Invalid Choice. Choose a valid option.")
        
#31
pos_count = 0
neg_count = 0

while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    if num > 0:
        pos_count += 1
    else:
        neg_count += 1

print(f"Positive numbers: {pos_count}")
print(f"Negative numbers: {neg_count}")


#32
start = int(input("Enter start number: "))
end = int(input("Enter end number: "))

current = start
while current <= end:
    if current > 1:
        is_prime = True
        divisor = 2
        while divisor * divisor <= current:
            if current % divisor == 0:
                is_prime = False
                break
            divisor += 1
        if is_prime:
            print(current, end=" ")
    current += 1
print()

#33
numbers = [12, 40, 21, 31, 10, 7, 5]
i = 0

while i < len(numbers):
    if numbers[i] < 20:
        print(numbers[i], end=" ")
    i += 1
print()

#34
numbers = [45, 60, 12, 75, 30, 55, 8, 90]
i = 0

while i < len(numbers):
    if numbers[i] > 50:
        numbers[i] = 0
    i += 1

print(numbers)

#35
numbers = [15, 25, 30, 45, 60, 12, 90, 7]
count = 0
i = 0

while i < len(numbers):
    if numbers[i] % 3 == 0 and numbers[i] % 5 == 0:
        count += 1
    i += 1

print(f"Total count: {count}")

#36
numbers = [10, 15, 25, 30, 45]
is_sorted = True
i = 0

while i < len(numbers) - 1:
    if numbers[i] > numbers[i+1]:
        is_sorted = False
        break
    i += 1

if is_sorted:
    print("sorted")
else:
    print("not sorted")
    

#37
i = 97  
while i <= 122: 
    print(chr(i), end=" ")
    i += 1
print()

#38
pages = [45, 30, 50, 40]
i = 0

while i < len(pages):
    print(f"Chapter {i + 1} has {pages[i]} pages")
    i += 1
    
#39
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
common = []
i = 0

while i < len(list1):
    if list1[i] in list2 and list1[i] not in common:
        common.append(list1[i])
    i += 1

print("Common numbers:", common)

#40
tables = [2, 4, 6, 7, 8]
t_idx = 0

while t_idx < len(tables):
    num = tables[t_idx]
    print(f"Multiplication table of {num}:")
    i = 1
    while i <= 10:
        print(f"{num} x {i} = {num * i}")
        i += 1
    print("-" * 20)
    t_idx += 1
    
#41
numbers = [10, 15, 25, 30, 45]
has_duplicate = False
i = 0

while i < len(numbers):
    j = i + 1
    while j < len(numbers):
        if numbers[i] == numbers[j]:
            has_duplicate = True
            break
        j += 1
    if has_duplicate:
        break
    i += 1

if has_duplicate:
    print("has Duplicates")
else:
    print("no duplicates")