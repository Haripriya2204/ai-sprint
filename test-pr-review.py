# sample_test.py

def add(a,b):
 return a+b

def multiply(x, y):
    result = 0
    for i in range(y):
        result = result + x
    return result

def divide(a, b):
    return a / b

def process(data):
    for i in range(len(data)):
        if data[i] == 0:
            data[i] = 1
    return data
