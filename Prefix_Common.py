class Solution(object):
    def longestCommonPrefix(self, strs):
        strs.sort()
        arr=""
        i=0
        while i< len(strs[0]):
            if strs[0][i] == strs[len(strs)-1][i]:
                arr+=strs[0][i]
            else:
                break
            i+=1
        return arr    
