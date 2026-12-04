import unittest

class LCM:
    def longestCommonPrefix1(self, strs):
        if len(strs) == 0: 
            return ""

        # sort the strs arr as per length 
        strs.sort(key=len)

        res = strs[0]

        for s in strs[1:]:
            ans = self.match(s, res)
            print(ans)
            if not ans:
                return ""
            res = ans

        return res

    def match(self, str1, str2):
        res = ""
        for s1, s2 in zip(str1, str2): # zip list(zip('abcdefg', range(3), range(4)))[('a', 0, 0), ('b', 1, 1), ('c', 2, 2)
            if s1 == s2:
                res += s1
            else: break
        return res
    
    def longestCommonPrefix2(self, strs):
        if not strs:
            return ""
        
        prefix = strs[0]

        for s in strs[1:]:
            # Run this loop untill you find smallest matching substring
            while not s.startswith(prefix):
                prefix = prefix[:-1] # return entire string except the last character
                if not prefix:
                    return ""

class TestLCM(unittest.TestCase):
    def test_longestCommonPrefix1(self):
        lcm = LCM()
        strs = ["flower", "flow", "fly"]
        self.assertEqual(lcm.longestCommonPrefix1(strs), "fl")

if __name__ == "__main__":
    unittest.main()