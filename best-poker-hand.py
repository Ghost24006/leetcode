from collections import Counter
class Solution:
    def bestHand(self, ranks: list[int], suits: list[str]) -> str:
        if len(set(suits)) == 1 :
            return "Flush"
        c = Counter(ranks)
        max_freq = max(c.values())

        if max_freq >= 3 :
            return "Three of a Kind"
        
        elif max_freq == 2 :
            return "Pair"
        
        else :
            return "High Card"
            