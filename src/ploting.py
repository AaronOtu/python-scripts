# %% 
import matplotlib.pyplot as plt
import numpy as nb
import pandas as pd


x = nb.array([1, 2, 3, 4, 5])
y = nb.array([10, 20, 25, 30, 40])
plt.plot(x, y)
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Simple Line Plot')
plt.show()
# def words_to_number(words):
    # units = {
    #     "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
    #     "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    #     "ten": 10, "eleven": 11, "twelve            : 12, "thirteen": 13,
    #     "fourteen": 14, "fifteen": 15, "sixteen
    #     "seventeen": 17, "eighteen": 18, "nineteen": 19