class RemoveElementSoln:
    def removeLongestElem(self, nums, val):
        k = 0
        for i in range(0, len(nums)): # 3 -> 2
            if val == nums[i]: # true
                for j in range(len(nums) - 1, i, -1): # j = 5 -> 0
                    if(nums[j] == val): # False
                        continue 
                    else:
                        tmp = nums[j]  # [2,2,3,3]
                        nums[j] = nums[i]
                        nums[i] = tmp
                        k += 1 # Swap 
               
        return k
    
soln = RemoveElementSoln()

nums = [3,2,2,3]
print(soln.removeLongestElem(nums,3))
print(nums)

nums = [0,1,2,2,3,0,4,2]
print(soln.removeLongestElem(nums,2))
print(nums)