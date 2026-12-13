class Solution:
    def replaceDigits(self, s: str) -> str:
        lst = list(s)
        for i in range(1,len(lst),2):
            shift = int(lst[i])
            value = ord(lst[i-1])
            final = value + shift 
            lst[i] = chr(final)
        return "".join(lst)
