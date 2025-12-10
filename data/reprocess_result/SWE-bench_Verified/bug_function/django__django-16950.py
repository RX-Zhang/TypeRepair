def add_fields(self, form, index):
    super().add_fields(form, index)
    if self._pk_field == self.fk:
        name = self._pk_field.name
        kwargs = {'pk_field': True}
    else:
        name = self.fk.name
        kwargs = {'label': getattr(form.fields.get(name), 'label', capfirst
            (self.fk.verbose_name))}
    if (self.fk.remote_field.field_name != self.fk.remote_field.model._meta
        .pk.name):
        kwargs['to_field'] = self.fk.remote_field.field_name
    if self.instance._state.adding:
        if kwargs.get('to_field') is not None:
            to_field = self.instance._meta.get_field(kwargs['to_field'])
        else:
            to_field = self.instance._meta.pk
        if to_field.has_default():
            setattr(self.instance, to_field.attname, None)
    form.fields[name] = InlineForeignKeyField(self.instance, **kwargs)