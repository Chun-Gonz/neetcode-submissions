class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        newNums = sorted(nums1+nums2)

        if newNums==[]:
            return 

        size = len(newNums)

        if (size%2)!=0:
            medianIndex = size//2
            return newNums[medianIndex]
        else:
            firstIndex = size//2
            secondIndex = firstIndex-1
            median = (newNums[firstIndex]+newNums[secondIndex])/2
            return median



        
        