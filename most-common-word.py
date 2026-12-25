class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        p = paragraph.lower()

        for x in "!?',;.":
            p = p.replace(x, " ")

        b = set(banned)
        d = {}

        for x in p.split():
            if x not in b:
                d[x] = d.get(x, 0) + 1

        return max(d, key=d.get)