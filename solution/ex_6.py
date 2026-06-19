#!/usr/bin/env python3
import json
import sys

from librip.ctxmngrs import timer
from librip.decorators import print_result
from librip.gens import field, gen_random
from librip.iterators import Unique as unique

path = None
try:
    path = sys.argv[1]
except IndexError:
    print('empty path')
    exit(1)

with open(path) as f:
    data = json.load(f)



@print_result
def f1(arg):
    return sorted(unique(field(arg, 'job-name'), ignore_case=True), key=lambda x: x.lower())


@print_result
def f2(arg):
    return list(filter(lambda x: str(x).lower().startswith('программист'), arg))


@print_result
def f3(arg):
    return list(map(lambda x: x + ' с опытом Python', arg))


@print_result
def f4(arg):
    salaries = [_ for _ in gen_random(100000, 200000, len(arg))]
    result = list(zip(arg, salaries))
    return ['{0}, зарплата {1} руб.'.format(i[0], i[1]) for i in result]

with timer():
    f4(f3(f2(f1(data))))
