from  collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        # one bucket for each count
        buckets = [[] for _ in range(len(nums)+1)]
        for value, count in counts.items():
            buckets[count].append(value)
        
        result = []
        for count in range(len(nums), 0, -1):
            if buckets[count]:
                result = result + buckets[count]
            if len(result) >= k:
                break

        return result
        