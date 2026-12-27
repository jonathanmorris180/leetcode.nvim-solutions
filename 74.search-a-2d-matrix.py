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
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # Can be done by binary searching each index 0
        # then searching the closest matching array

        l, r = 0, len(matrix) - 1
        found = []

        while l <= r:
            mid = (l + r) // 2
            # Specific condition to check if we found the right row
            if matrix[mid][0] <= target and matrix[mid][-1] >= target:
                found = matrix[mid]
                break
            elif matrix[mid][0] > target:
                r = mid - 1
            else:
                l = mid + 1

        if not found:
            return False

        l, r = 0, len(found) - 1

        while l <= r:
            mid = (l + r) // 2
            if found[mid] == target:
                return True
            elif found[mid] > target:
                r = mid - 1
            else:
                l = mid + 1

        return False


# @leet end

