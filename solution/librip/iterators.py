# Итератор для удаления дубликатов
import collections


class Unique(object):
    def __init__(self, items, **kwargs):
        if not isinstance(items, collections.Iterable):
            raise ValueError('Items must be iterable')

        self.unique_set = set()
        self.items = iter(items) if isinstance(items, list) else items

        self.ignore_case = kwargs.get('ignore_case', False)

    def __next__(self):
        while True:
            result = next(self.items)

            unique_result = result if not self.ignore_case else str(result).lower()
            if unique_result not in self.unique_set:
                self.unique_set.add(unique_result)
                return result
            else:
                continue

    def __iter__(self):
        return self
