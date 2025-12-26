class Book():
    def __init__(self,title,author,pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} is written by {self.author}"
    
    def __len__(self):
        #return f"Total pages of {self.title} is {self.pages}"  --> writtens TypeError: 'str' object cannot be interpreted as an integer.
        return self.pages
    
    def __del__(self):
        print("A book object has been deleted")
    

mybook = Book("Beautiful India","Susheelk",541)
print(mybook)
print(len(mybook))
del(mybook)