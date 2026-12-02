class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencyMap = defaultdict(int)
        result = []

        for num in nums:
            frequencyMap[num] += 1

        buckets = [[] for i in range(len(nums))]

        for key, value in frequencyMap.items():
            buckets[value-1].append(key)

        for i in range(len(buckets)-1, -1, -1):
            bucketItems = buckets[i]
            if len(bucketItems) > 0:
                result.extend(bucketItems)
            
            if len(result) == k:
                return result