class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [0] * n
        suffix = [0] * n
        output = []

        for i in range(n):
            if i == 0:
                prefix[i] = 1
                suffix[n - (i + 1)] = 1
            else:
                prefix[i] = prefix[i - 1] * nums[i - 1]
                suffix[n - (i + 1)] = suffix[n - i] * nums[n - i]

            
        for i in range(n):
            output.append(prefix[i] * suffix[i])


        return output

        

        