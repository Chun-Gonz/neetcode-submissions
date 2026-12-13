class MedianFinder:

    def __init__(self):

        self.integers = []

    def addNum(self, num: int) -> None:

        self.integers.append(num)
        self.integers = sorted(self.integers)
        

    def findMedian(self) -> float:

        if self.integers==[]:
            return

        size = len(self.integers)

        if (size%2)!=0:
            median = self.integers[size//2]
            return median
        else:
            first_num = size//2
            second_num = first_num-1
            median = (self.integers[first_num]+self.integers[second_num])/2
            return median
        
        
        