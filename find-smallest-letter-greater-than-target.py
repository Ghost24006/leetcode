class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        n = len(letters)
        l = 0
        r = n - 1

        while l <= r :
            mid = (l + r) // 2
            if letters[mid] > target :
                r = mid - 1
            elif letters[mid] <= target :
                l = mid + 1
        # l % n kyu ? cz agr last me l pura chala gya end tk still condition satisfy nhi hui to question me diya hai ki letters[0] return krna hai
        return letters[l%n]