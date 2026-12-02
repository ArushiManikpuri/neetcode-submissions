class Solution:
    import heapq
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        char_freq = {}
        for n in nums:
            char_freq[n] = char_freq.get(n,0) + 1
        
        min_heap = []

        for num, freq in char_freq.items():
            heapq.heappush(min_heap, (freq,num))

            if len(min_heap) > k:
                heapq.heappop(min_heap)
        return [m for n,m in min_heap]


        