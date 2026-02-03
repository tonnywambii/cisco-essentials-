# X=5 
# Y="John McJone"
# print( type(X));print(type(Y))

## defining my own function 
# def my_function(x):
#     for i in range(5):
#         print("Hello World to " ,x)

#         #calling the function 
# my_function("John McJone")

# using the global keyword to modify the global variable inside of a function 
X=10
def my_function():
    global X
    X=5
    print("Value of X inside function:", X)
my_function()
print("Value of X outside function:", X)