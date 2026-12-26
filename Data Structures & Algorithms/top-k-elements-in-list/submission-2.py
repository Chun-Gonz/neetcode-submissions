class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        numCount = {}

        for num in nums:
            if num not in numCount:
                numCount[num]=1
            else:
                numCount[num]+=1
        
        result = []
        size = len(numCount)

        for i in range(0, k):
            largest = max(numCount, key=numCount.get)
            result.append(largest)
            del numCount[largest]
        return result




       


            


        


        

