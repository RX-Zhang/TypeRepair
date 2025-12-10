def contribute_to_class(self, cls, name, **kwargs):
    super().contribute_to_class(cls, name, **kwargs)
    if not cls._meta.abstract:
        signals.post_init.connect(self.update_dimension_fields, sender=cls)