def num_hashing(m, n):

    # create dictionary
    freq_map = {}
    for num in m:
        freq_map[num] = freq_map.get(num, 0) + 1

    count_list = []
    for i in range(len(n)):
        if n[i] in freq_map:
            count_list.append(freq_map[n[i]])
        else:
            count_list.append(0)

    return count_list

m = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
n = [10, 111, 1, 9, 5, 67, 2]
print(num_hashing(m, n))