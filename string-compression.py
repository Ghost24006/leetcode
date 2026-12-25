class Solution:
    def compress(self, chars: list[str]) -> int:
        n = len(chars)
        read = 0
        write = 0

        while read < n :
            cur_char = chars[read]
            c = 0
            while read < n and chars[read] == cur_char :
                c += 1
                read += 1
            
            chars[write] = cur_char
            write += 1

            if c > 1 :
                for i in str(c) :
                    chars[write] = i
                    write += 1
            
        return write