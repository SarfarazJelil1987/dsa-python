def char_hashing(a, b):

    freq_map = {}
    for char in a:
        freq_map[char] = freq_map.get(char, 0) + 1

    count_list =  []
    for i in range(len(q)):
        if q[i] in freq_map:
            count_list.append(freq_map[q[i]])
        else:
            count_list.append(0)

    return count_list

s = "azyxyyzaaaa"
q = ["d", "a", "y", "x"]
print(char_hashing(s, q))