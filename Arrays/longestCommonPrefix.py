# here we have to find the long prefix which is common in all given strings


strs = ["flower","flow","flight"]

def solution(strs):
    prefix = strs[0]
     # we take the first string as our prefix and use this to compare with the other strings, we will also keep decreasing it until we find the common prefix

    for word in strs[1:]: # start comparison from the second string
        while not word.startswith(prefix): 
            prefix = prefix[:-1]

    # while our word(other strings from str) dont start with the prefix, we decrease it by one(remove one aplhabet) from the back until our string starts with the prefix(the reduced one )

            if prefix == "":
                return ""
            # if the prefix gets reduced to nothing, we return an empty string, meaning that theres no common prefix 

    return prefix  
        
print(solution(strs))