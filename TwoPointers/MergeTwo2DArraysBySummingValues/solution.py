def mergeArrays(nums1: list[list[int]], nums2: list[list[int]]) -> list[list[int]]:
    i, j = 0, 0
    result = []
    while i < len(nums1) and j < len(nums2):
        if nums1[i][0] == nums2[j][0]:
            res = nums1[i][1] + nums2[j][1]
            result += [[nums1[i][0], res]]
            i += 1
            j += 1
        elif nums1[i][0] < nums2[j][0]:
            result.append(nums1[i])
            i += 1
        elif nums1[i][0] > nums2[j][0]:
            result.append(nums2[j])
            j += 1
    while i < len(nums1):
        result.append(nums1[i])
        i += 1
    while j < len(nums2):
        result.append(nums2[j])
        j += 1
    return result


nums1 = [[2, 4]]
nums2 = [[5, 6]]

print(mergeArrays(nums1, nums2))
