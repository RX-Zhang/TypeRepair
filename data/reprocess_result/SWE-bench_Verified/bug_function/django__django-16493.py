def deconstruct(self):
    name, path, args, kwargs = super().deconstruct()
    if kwargs.get('max_length') == 100:
        del kwargs['max_length']
    kwargs['upload_to'] = self.upload_to
    if self.storage is not default_storage:
        kwargs['storage'] = getattr(self, '_storage_callable', self.storage)
    return name, path, args, kwargs