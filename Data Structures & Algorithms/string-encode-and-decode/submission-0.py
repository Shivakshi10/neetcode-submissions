class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for s in strs:
            ans = ans +str(len(s))+"#"+s
        return ans

    def decode(self, s: str) -> List[str]:
        res= []
        i = 0
        while i<len(s):
            num = i
            while s[num] != "#":
                num +=1
            length = int(s[i:num])
            i = num +1
            num = i+length
            res.append(s[i:num])
            i=num
        
        return res

