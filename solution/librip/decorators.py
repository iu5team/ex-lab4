import functools


def print_result(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        print(func.__name__)

        if isinstance(result, list):
            print('\n'.join(list(map(str, result))))
        elif isinstance(result, dict):
            print('\n'.join(['{0} = {1}'.format(k, v) for k, v in result.items()]))
        else:
            print(result)

        return result

    return wrapper
