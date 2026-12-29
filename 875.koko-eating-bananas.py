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
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        # Thought there might have been a trick to this one,
        # but actually, I think it basically involves doing the
        # calculation on the entire array each time and
        # binary searching for the right answer

        # Sort the input
        piles.sort()
        lower = 1
        upper = piles[-1]

        # Find the optimal solution with binary search
        l, r = 0, len(piles) - 1
        while l <= r:
            mid = (l + r) // 2
            # try the current candidate
            currRes = self.getRes(piles, piles[mid])
            if currRes == h:
                return piles[mid]
            elif currRes < h:
                upper = piles[mid]
                r = mid - 1
            else:
                lower = piles[mid]
                l = mid + 1

        # Now binary search the upper and lower bounds
        l, r = lower, upper
        best = lower
        while l <= r:
            mid = (l + r) // 2
            # try the current candidate
            currRes = self.getRes(piles, mid)
            # Don't return immediately when currRes == h
            # as it's possible there is another, lower
            # currRes that also == h
            if currRes <= h:
                # This is the best we have seen
                # since you still eat all the
                # bananas with extra time to
                # spare (mid < h here)
                best = mid
                r = mid - 1
            else:
                # We don't update best here
                # because this can't be a correct
                # answer (using mid would mean)
                # not all bananas get eaten
                l = mid + 1

        return best

    def getRes(self, piles: list[int], curr: int) -> int:
        res = 0
        for pile in piles:
            res += ceil(pile / curr)
        return res


# @leet end

