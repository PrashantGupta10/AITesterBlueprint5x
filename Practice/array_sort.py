# Below program performs sorting of the given array elements in descending order 
# arr = [3,7,2,9,1]

# print(arr)
# for i in range(0, len(arr), 1):
#     for j in range(i + 1, len(arr), 1):
#         if arr[i] < arr[j]:
#             temp =arr[i]
#             arr[i] = arr[j]
#             arr[j] = temp
#         else:
#             continue

# print(*arr)
# print(arr[-1])

# array sorting in ascending
arr = [13,27,72,59,41]

print(arr)
for i in range(0, len(arr), 1):
    for j in range(i + 1, len(arr), 1):
        if arr[i] > arr[j]:
            temp =arr[i]
            arr[i] = arr[j]
            arr[j] = temp
        else:
            continue

print(*arr)
print(arr[-1]) #prints maximum number


#below code finds the maximum number from the range of numbers
#sample input
#5
#8 6 9 4 5

# n = int(input("Enter the number of elements: "))
# arr = [int(x) for x in input().split()[:n]]
# arr = arr[:n]
# #print(arr)
# temp = arr[0]
# for i in range(0, len(arr), 1):    
#     if temp<arr[i]:
#         temp=arr[i]
#     else:
#         continue

# print(temp)