# @leet imports start
import bisect
import collections
import copy
import datetime
import functools
import heapq
import io
import itertools
import json
import math
import operator
import random
import re
import statistics
import string
import sys
from bisect import *
from builtins import *
from collections import *
from copy import *
from datetime import *
from functools import *
from heapq import *
from io import *
from itertools import *
from json import *
from math import *
from operator import *
from random import *
from re import *
from statistics import *
from string import *
from sys import *
from typing import *

# @leet imports end


# @leet start
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # First, we find the index of the minimum element
        # and then we can search the correct side of the
        # array

        l, r = 0, len(nums) - 1
        lowest = 0
        isRotated = nums[0] > nums[-1]

        while l <= r and isRotated:
            mid = (l + r) // 2
            if nums[mid] >= nums[0]:
                # Search to the right
                l = mid + 1
            else:
                r = mid - 1
                lowest = mid

        highest = lowest - 1

        if isRotated:
            if target >= nums[0]:
                l, r = 0, highest
            else:
                l, r = lowest, len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                r = mid - 1
            else:
                l = mid + 1

        return -1


# @leet end
