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
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # This can be done by checking the count of each character in
        # the current sliding window. If the count of each character is
        # the same and the size of the window is the same, return `True`

        l, r = 0, 0

        # Get initial counts of s1
        s1Counts = defaultdict(int)
        for s in s1:
            s1Counts[s] = s1Counts[s] + 1

        s2Counts = defaultdict(int)

        while r < len(s2):
            if s2[r] in s1Counts:
                s2Counts[s2[r]] = s2Counts[s2[r]] + 1
                while l < r and (
                    r - l + 1 > len(s1)
                    or s1Counts[s2[l]] == 0
                    or s2Counts[s2[l]] > s1Counts[s2[l]]
                    or s2Counts[s2[r]] > s1Counts[s2[r]]
                ):
                    # Decrease the window size
                    s2Counts[s2[l]] = max(s2Counts[s2[l]] - 1, 0)
                    l += 1
                if r - l + 1 == len(s1):
                    return True
                r += 1
            else:
                # Restart the window on the next char
                r, l = r + 1, r + 1
                s2Counts = defaultdict(int)

        return False


# @leet end
