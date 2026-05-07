"""write a python program to read contents of a file 
split the contents into words
display the word along with their frequencies in descending order of frequency."""


import string
file = open("story.txt", "w")
file.write("Once upon a time, there was a little girl")
file.close()
file = open("story.txt", "r")
tent = file.read().lower()
for ch in string.punctuation:
    tent = tent.replace(ch, "")

words = tent.split()
word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
sorted_word_count = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
for word, count in sorted_word_count:
    print(f"{word}: {count}")

