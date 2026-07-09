numbers = [10, 20, 30, 40, 50]
target = 40
for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found at index", i)
        break

# another example
num = [39, 70, 40, 56, 78]
target = 55
for i in range(len(numbers)):
    if num[i] == target:
        print("Element found")
    else:
        print("element not found")
        break