# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int
        :rtype: int
        """
        # for i in range(n, -1, -1):
        #     if isBadVersion(i) == False:
        #         return i+1

        low = 1
        high = n

        if n == 1:
            return n

        while low < high:
            mid = (low + high) // 2

            if isBadVersion(mid):
                high = mid
            else:
                low = mid + 1
        
        
        return low
        