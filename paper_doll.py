'''
PAPER DOLL: Given a string, return a string where for every character in the original there are three characters
paper_doll('Hello') --> 'HHHeeellllllooo'
paper_doll('Mississippi') --> 'MMMiiissssssiiippppppiii'
'''
def tripplestring(word):
    mystring = ''
    for char in word:
        mystring += char * 3
    return mystring

print(tripplestring('Hello'))
print(tripplestring('India'))

