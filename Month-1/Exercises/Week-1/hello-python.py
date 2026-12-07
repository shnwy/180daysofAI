# Exercise 0 : what's your fav color?
color = "blue"


# Exercise 1

pi = 3.14159 # approximate
diameter = 3

# Create a variable called 'radius' equal to half the diameter

radius = diameter / 2


# Create a variable called 'area', using the formula for the area of a circle: pi times the radius squared

area = pi * (radius ** 2 )







# Exercise 2

########### Setup code - don't touch this part ######################
# If you're curious, these are examples of lists. We'll talk about 
# them in depth a few lessons from now. For now, just know that they're
# yet another type of Python object, like int or float.
a = [1, 2, 3]
b = [3, 2, 1]
######################################################################

# Your code goes here. Swap the values to which a and b refer.
# If you get stuck, you can always uncomment one or both of the lines in
# the next cell for a hint, or to peek at the solution.

c = b
b = a
a = c







# Exercise 3a

# Add parentheses to the following expression so that it evaluates to 1.

# 5 - 3 // 2

(5 - 3) // 2 # output: 1





# Exercise 3b

# Add parentheses to the following expression so that it evaluates to 0.
# 8 - 3 * 2 - 1 + 1

(8 - 3 * 2) - (1 + 1)





# Exercise 4

# Variables representing the number of candies collected by alice, bob, and carol
alice_candies = 121
bob_candies = 77
carol_candies = 109

all_candy = alice_candies + bob_candies + carol_candies 

# Your code goes here! Replace the right-hand side of this assignment with an expression
# involving alice_candies, bob_candies, and carol_candies
to_smash = all_candy % 3
