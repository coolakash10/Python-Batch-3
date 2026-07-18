nums = [1,1,2,3,4]  # n*4bytes = O(n)
n = len(nums) # 4bytes = O(1)
ans = [] # O(n)
for i in range(n):
    a = nums[i]
    isUniq = True
    for j in range(i+1, n):
        b = nums[j]
        if a==b:
            isUniq = False
    if isUniq:
        ans.append(a)
print(ans)

# in-place = O(2n)
# relative order  = [1,2,3,4] [2,4,1,3]
[1,1,2,3,4]
[1,2,3,4,1]
k=4


nums = [1,7,2,3,4] = O(n)
ans = [1,7,2,3,4] = O(n)