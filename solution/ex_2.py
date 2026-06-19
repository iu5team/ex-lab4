#!/usr/bin/env python3
from librip.gens import gen_random
from librip.iterators import Unique as unique

data = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
print([i for i in unique(data)])

data = list(gen_random(1, 3, 10))
print(data)
print([i for i in unique(data)])