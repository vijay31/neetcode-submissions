class MedianFinder:

    values = []

    def __init__(self):
        self.values = []


    def addNum(self, num: int) -> None:
        self.values.append(num)
        self.values.sort()
        

    def findMedian(self) -> float:
        if len(self.values) == 0:
            return None

        if len(self.values) %2 == 0:
            mid = len(self.values)//2
            return (self.values[mid-1]+self.values[mid])/2
        else:
            mid = len(self.values)//2
            return self.values[mid]