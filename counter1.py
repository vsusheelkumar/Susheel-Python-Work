from collections import Counter

sentence = "aaaabbbbbbccccdddeeeeeeffffffffffffffffff"
c = Counter(sentence)
print(c)

print(c.most_common(2))
print(list(c)) #converts to a list of unique elements
print(dict(c))
print(c.items()) # converts to a list of (elements,count) pairs

#text = "172.22.3.250  172.22.3.250 172.22.3.250 bcad dfddfdf ererere cvcvcv"
text = "172.22.3.250,172.22.3.250,172.22.3.250,bcad,dfddfdf,ererere,cvcvcv"

#d = Counter(text.split())
d = Counter(text.split(','))
print(d)