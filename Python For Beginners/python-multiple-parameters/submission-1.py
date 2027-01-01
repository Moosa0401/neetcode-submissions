def two_sum(x, y):
    print(x + y)

def three_sum(x, y, z):
    print(x + y + z)

def num_sum(*arg):
    # sum = 0
    # for i in arg:
    #     sum += i
    # print(sum)
    print(sum(arg))


num_sum(7, 10)
num_sum(3, 5, 8)
num_sum(10, 9)
num_sum(5, 14, 6)

# # do not modify below this line
# two_sum(10, 9)
# three_sum(5, 14, 6)
