# 26. Remove Duplicates from Sorted Array

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        if not nums:
            return 0 # Edge case handling 
        
        write = 1 # two-pointer technique (read and write)
        #list is already sorted, the very first item at index 0 is guaranteed to be unique...

        for read in range(1, len(nums)):
            if nums[read] != nums[write-1]: #the list is sorted...any duplicate will appear right next to it fs
                nums[write] = nums[read] 
                # Overwrites the slot at write with this newly found unique number
                write += 1 #write forward by 1 simply... lovely
                
        return write
        #the final answer required to give for evaluation