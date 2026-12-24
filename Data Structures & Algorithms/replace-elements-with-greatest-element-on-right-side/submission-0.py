class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        size = len(arr)
        prev = arr[size-1]
        for i in range(len(arr)-2, -1, -1):
            temp = prev
            prev = max(prev, arr[i])
            arr[i] = temp
        arr[-1] = -1
        return arr
