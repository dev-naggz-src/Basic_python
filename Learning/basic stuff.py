
import sys
import argparse


# BASIC DATA TYPES

string = "This is a string"
print(string)

var1= "F-STRING"
f_string = f"This is an {var1}"
print(f_string)

integer = 123435
print(f"{integer} is a integer")

floater = 213423.212434
print(f"{floater} is a float")

bool_true = True
bool_false = False
print(bool_true)
print(bool_false)

# LOCAL SCOPE - basic function var answer is local scope to this function

def greeting(name,greets):
    if greeting == "hello":
        answer = 'Hello'
    elif greets == "goodbye":
        answer = "Goodbye"
    else:
        answer = "I didnt quite get that"

    return print(f"{answer} {name}")

greeting("John", "goodbye")

# answer is global scope in comparison to the local scope answer var in the greeting function
answer = "SOmething random"
print(answer)


# LAMBDAS

# Basic lambda function
calculate = lambda x, y, z: x * y + z
print(calculate(2, 5, 4))

# Sort list of tuples by second element using lambda
students = [("Alice", 85), ("Bob", 90), ("Charlie", 78)]
sorted_by_grade = sorted(students, key=lambda student: student[1])
print(sorted_by_grade)

# Sort strings by length using lambda
words = ["python", "java", "c", "javascript"]
sorted_by_length = sorted(words, key=lambda word: len(word))
print(sorted_by_length)

print("Number of arguments: {}".format(len(sys.argv)))
print("Argument(s) passed: {}".format (str(sys.argv)))


def sum_numbers(first, second):
    return first + second


# *ARGS & **KWARGS

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "-f", "--first_number",
        required=True,
        type=int,
        help="Type in the first number"
    )

    parser.add_argument(
        "-s", "--second_number",
        required=True,
        type=int,
        help="Type in the second number"
    )

    args = parser.parse_args()
    print(args)
    result = sum_numbers(args.first_number, args.second_number)
    print(f"Sum: {result}")

def concatenate1(*args):
    sentence = ""
    for arg in args:
        sentence += arg + " "
    return sentence

print(concatenate1("This", "is", "Python", "code"))


def concatenate2(**kwargs):
    sentence = ""
    for arg in kwargs.values(): # use value method to only show the values (not the keys)
        sentence += arg + " "
    return sentence

print(concatenate2(a="This", b="is", c="Python", d="code"))


# CLOSURES

def closure(x):
    y = 10

    def second_func():
        z = x + y
        return z

    return second_func()

print(closure(30))



def lambda_closure():
    name = "Python"
    return lambda: print(f"Hello {name}")

greeter = lambda_closure() # creating the closure
greeter()


def make_appender():
    item_list = []
    def appender(new_item):
        item_list.append(new_item)
        return item_list
    return appender

appender = make_appender() # creating the closure
print(appender("First item"))
print(appender("Second item"))
print(appender("Third item"))



# main statement to run main func at top level

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(1)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


# higher order function - function that takes one or more functions as an argument

'''
map - applies the square function to all elements in a list
'''
def square(base):
    return base**2

print(list(map(square, [1, 2, 3, 4, 5])))


'''
filter - process an iterable (list, tuple, set) and create a new list of items 
that meet the condition the following is long way to do it (using a loop)
'''

number_list = [-2, -1, 0, 1, 2, -10, 20, 6, 7, 239048, -123413]

def extract_positive(numbers):
    positive_numbers = []
    for number in numbers:
        if number > 0 and number < 50:
            positive_numbers.append(number)
    return positive_numbers

print(extract_positive(number_list))


'''
filter replaces need to create for loop as above, above and creates a filer object
which is more efficient in memory
'''

filter_list = (filter(lambda x: 0> x, number_list))
print(filter_list) # returns filter object
print(list(filter_list)) # lists filter object


'''
sorted returns a list of values in ascending order (when no additional parameters are passed)
doesnt replace the original list
'''

numbers = [6, 9, 3, 1]
print(sorted(numbers)) # prints sorted numbers without assigning them to a var

numbers_sorted = sorted(numbers)
print(numbers_sorted) # prints sorted numbers that are stored in a new var.


