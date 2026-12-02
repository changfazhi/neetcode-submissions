class Solution:

    def encode(self, strs: List[str]) -> str:
        # inorder to encode this, we need a splitter which is prob like. a #, but then we also need to know how long the word is. So maybe like Hello5#
        res = ""
        for string in strs:
            n = len(string)
            # length, splitter, string
            #5#Hello5#World
            res += str(n) + "#" + string
        return res

    def decode(self, s: str) -> List[str]:
        # we know to have 2 pointers, the first pointer meet #, then you read between the 2 pointers to find the length of the string
        # we then move the second pointer to the first + 1 and then first pointer increment by the length found
        # between is the string, then move the second pointer to the first pointer

        # 5#Hello5#World 
        p1,p2 = 0,0
        res = []
        n = len(s)
        while p2 < n:
            while s[p1] != "#":
                p1 += 1
            length = int(s[p2:p1])
            while s[p2] != "#":
                p2 += 1
            p1 += length
            p2 += 1
            p1 += 1
            string = s[p2:p1]
            res.append(string)
            p2 += length

        return res
