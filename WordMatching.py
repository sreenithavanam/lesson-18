def match_words(words):
    crt = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            crt += 1
            lst.append(word)
            
        print("List of words with the first and last character same\n",lst)
        return crt
    count = match_words(['abc', 'cfc','zvy','jkj','asa'])
    print("Number of words have the first and last character same:", count)
    
    
        
        