def __call__(self, *args: object, **kwargs: object):
    """Call the MarkDecorator."""
    if args and not kwargs:
        func = args[0]
        is_class = inspect.isclass(func)
        if len(args) == 1 and (istestfunc(func) or is_class):
            store_mark(func, self.mark)
            return func
    return self.with_args(*args, **kwargs)