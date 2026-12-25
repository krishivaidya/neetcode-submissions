class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

       
        for i in range(0, len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue 
            l = i + 1
            r = len(nums) - 1
            while l < r:
                csum = nums[i] + nums[l] + nums[r]
                if csum == 0:
                    result.append([nums[i],nums[l],nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

                elif csum > 0:
                    r -= 1
        
                else:
                    l += 1
                
        return result
                    
            