def string_info_dict(words):
    result = {}

    for w in words:
        length = len(w)
        if length % 2 == 0:
            parity = "even"
        else:
            parity = "odd"

        result[w] = {
            "length": length,
            "parity": parity
        }

    return result

lst = ["data", "science"]
print(string_info_dict(lst))