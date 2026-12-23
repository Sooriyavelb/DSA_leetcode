class Solution:
    def threeSum(self, arr: list[int]) -> list[list[int]]:
        arr.sort()
        result=[]
        if len(arr)<3:
            return []

        for i in range(len(arr)-2):
            if i>0 and arr[i] == arr[i-1]:
                continue

            l,r=i+1,len(arr)-1

            while l<r:
                total=arr[i]+arr[l]+arr[r]

                if total == 0:
                    result.append([arr[i],arr[l],arr[r]])

                    while l<r and arr[l] == arr[l+1]: l+=1
                    while l<r and arr[r] == arr[r-1]: r-=1
                    r-=1
                    l+=1
                elif total>0:
                    r-=1
                else:
                    l+=1
        return result     


solution = Solution()
arr=[-1,-1,-1,2,0,0,1,2,0,3]
print(solution.threeSum(arr))