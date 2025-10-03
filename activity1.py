class myClass:
    __privateVar = 27;
    def __privMeth(Self):
        print("I am inside the class 'myClass'")
    def hello(Self):
        print("\nPrivate Variable value:", myClass.__privateVar)
        
foo = myClass()
foo.hello()
foo.__privMeth()
