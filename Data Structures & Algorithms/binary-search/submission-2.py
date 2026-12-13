class Solution:
    def search(self, nums: List[int], target: int) -> int:
        d , g = 0, len(nums) - 1
        if nums[d] == target :
                return(d)
        elif nums[g] == target :
                return(g)
        while d + 1 < g :
            center = (d+g)//2
            if nums[center] < target :
                d = center 
            elif nums[center] > target :
                g = center 
            else :
                return center
        return (-1)


