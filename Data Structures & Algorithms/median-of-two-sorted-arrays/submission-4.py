class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
       # find smaller array
       # how to solve, first assign left and right to smaller
       # then split each down middle, and get leftVal and rightVal of split
       # compare, and then re-binary search to shrink bounds and repeat
       
       
        if (len(nums1) <= len(nums2)):
            A = nums1
            B = nums2
        else:
            B = nums1
            A = nums2
        left1 = len(A) // 2
        left2 = (len(A) + len(B)) // 2 - left1
        lBin = 0
        rBin = len(A)
        while (lBin <= rBin):
            midBin = (lBin + rBin) // 2
            mid2 = (len(A) + len(B)) // 2 - midBin
            if (midBin - 1 < 0):
                lVal1 = float("-inf")
            else:
                lVal1 = A[midBin - 1]
            if (mid2 - 1 < 0):
                lVal2 = float("-inf")
            else:
                lVal2 = B[mid2 - 1]
            if (midBin >= len(A)):
                rVal1 = float("inf")
            else:
                rVal1 = A[midBin]
            if (mid2 >= len(B)):
                rVal2 = float("inf")
            else:
                rVal2 = B[mid2]
            if (lVal1 <= rVal2 and lVal2 <= rVal1):
                if ((len(A) + len(B)) % 2 == 0):
                    return (max(lVal1,lVal2) + min(rVal1, rVal2)) / 2
                else:
                    return min(rVal1, rVal2)
            elif (lVal1 >= rVal2):
                rBin = midBin - 1
            else:
                lBin = midBin + 1
            
                        

