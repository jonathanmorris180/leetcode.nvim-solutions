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
    def findMin(self, nums: list[int]) -> int:
        # Binary search to find the minimum.
        # If you land on an element that's > nums[0],
        # then you're in the left side of the sorted array.
        # Otherwise, you're in the right

        l, r = 0, len(nums) - 1
        bestMin = nums[0]
        isRotated = nums[0] > nums[-1]

        if not isRotated:
            return nums[0]

        while l <= r:
            mid = (l + r) // 2

            # >= because there could be an array where
            # mid is nums[0] (same element), e.g.,
            # [2, 1]
            if nums[mid] >= nums[0]:
                # we need to look to the right for
                # the min
                l = mid + 1
            else:
                # we need to look to the left
                # for the min
                r = mid - 1
            bestMin = min(bestMin, nums[mid])

        return bestMin


# @leet end

