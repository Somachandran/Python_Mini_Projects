def vowel_count(text):
    vowels,consonants = 0,0
    for texts in text:
        if texts in "aeiou":
            vowels += 1
        else:
            consonants += 1
    #return vowels,consonants

    print("vowels:",vowels)
    print("consonants:",consonants)

print(vowel_count("python"))