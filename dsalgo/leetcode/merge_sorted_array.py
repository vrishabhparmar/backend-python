class MergeSortedArray:
    def mergesort(self, num1, num2, m, n):
        if n == 0:
            return
        elif m == 0:
            for i in num2:
                num1.append(i)
        
        for i in range(0,len(num1)):
           for j in range(0,len(num2)):
               if (num1[i] > num2[j]):
                   temp = num1[i]
                   num1[i] = num2[j]
                   num2[j] = temp
                   i += 1
               else:
                   j+=1

        print(num1)
               


sol = MergeSortedArray()

sol.mergesort([1,2,3,0,0,0], [2,5,6], 6, 3)
