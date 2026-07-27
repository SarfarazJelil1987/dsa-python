def store_frequency_dict(nums):

    freq_map = {}
    for num in nums:
        freq_map[num] = freq_map.get(num, 0) + 1

    return freq_map

print(store_frequency_dict([1,3,5,5,0,1,1,1,2,4,2]))