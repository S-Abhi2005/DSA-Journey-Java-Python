class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        i=0
        j=1
        if nums[i]%2==0:
            i+=1
        while j<=len(nums)-1:
            if nums[j]%2==0:
                nums[i],nums[j]=nums[j],nums[i]
                i+=1
            j+=1
        return nums
        