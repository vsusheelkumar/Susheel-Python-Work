'''
MASTER YODA: Given a sentence, return a sentence with the words reversed
master_yoda('I am home') --> 'home am I'
master_yoda('We are ready') --> 'ready are We'
'''

def reverse_word(word):
    rev_word = word.split(" ")
    #print(rev_word[::-1]) # output: ['home', 'am', 'I'], but we want it as string and not as list
    return " ".join(rev_word[::-1])
    
print(reverse_word("I am home"))
print(reverse_word("Susheel is my name"))