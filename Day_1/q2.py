numbers = input("Enter numbers separated by commas: ")

num_list = numbers.split(",")

even = 0
odd = 0

for num in num_list:
    n = int(num)

    if n % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even Numbers:", even)
print("Odd Numbers:", odd)