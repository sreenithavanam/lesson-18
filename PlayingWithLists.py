L = [4, 5, 6, 1, 3, 9, 7, 10]
print("Original list:", L)

count = 0

for i in L:
    count += i
    
    avg = count/len(L)
    
    print("Sum = ", count)
    print("Average =", avg)
    
    L.sort()
    
    print("Smallest element is:", L[0])
    
    print("Smallest element is:", L[-1])