def get_template_directories():
    cwd = Path.cwd()
    items = set()
    for backend in engines.all():
        if not isinstance(backend, DjangoTemplates):
            continue
        for dir in backend.engine.dirs:
            if dir:  # skip empty strings
                items.add(cwd / to_path(dir))
        for loader in backend.engine.template_loaders:
            if not hasattr(loader, 'get_dirs'):
                continue
            for directory in loader.get_dirs():
                if directory and not is_django_path(directory):  # skip empty strings
                    items.add(cwd / to_path(directory))
    return items
