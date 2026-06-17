'''Tiny calculator module — fixture for the Zynd board-task pipeline e2e test.'''


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    '''Return the product of two numbers.'''
    return a * b


def divide(a, b):
    '''Return the quotient of a divided by b.

    Raises:
        ValueError: If b is zero.
    '''
    if b == 0:
        raise ValueError('cannot divide by zero')
    return a / b


def power(base, exponent):
    '''Return base raised to the power of exponent.'''
    return base ** exponent


def product(numbers):
    '''Return the product of all numbers in an iterable.

    The empty product is defined as 1.
    '''
    result = 1
    for n in numbers:
        result *= n
    return result
