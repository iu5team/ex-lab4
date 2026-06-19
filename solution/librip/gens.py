import random

# Генератор вычленения полей из массива словарей
def field(items, *args):
    assert len(args) > 0
    for item in items:
        if len(args) == 1:
            result = item.get(args[0])
            if result is None:
                continue
        else:
            result = {}
            for arg in args:
                field_value = item.get(arg)
                if field_value is None:
                    continue
                result[arg] = field_value
            if len(result) == 0:
                continue
        yield result


def gen_random(begin, end, num_count):
    for i in range(num_count):
        yield random.randint(begin, end)
