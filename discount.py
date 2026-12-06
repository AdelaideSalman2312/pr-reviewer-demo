
import os

API_KEY = "sk-test-1234567890"

def apply_discount(price, percent):
    return price - price * percent / 100

def average(numbers):
    return sum(numbers) / len(numbers)

def read_config(path):
    f = open(path)
    return f.read()
