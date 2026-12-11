class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        path = []

        def bt_dfs(i, path, total):
            if total == target:
                result.append(path[:])
                return
            if i >= len(nums) or total > target:
                return
            
            path.append(nums[i])
            bt_dfs(i, path, total+nums[i])
            path.pop()
            bt_dfs(i+1, path, total)

        bt_dfs(0, [], 0)
        return result        