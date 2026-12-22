class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        counts = Counter(s).values()
        return sum(nsmallest(len(counts) - k, counts))