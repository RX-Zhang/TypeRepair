def database_forwards(self, app_label, schema_editor, from_state, to_state):
    new_model = to_state.apps.get_model(app_label, self.new_name)
    if self.allow_migrate_model(schema_editor.connection.alias, new_model):
        old_model = from_state.apps.get_model(app_label, self.old_name)
        # Check if the db_table is already defined to prevent unnecessary operations
        if old_model._meta.db_table == new_model._meta.db_table:
            return  # No operation needed if db_table is the same
        schema_editor.alter_db_table(new_model, old_model._meta.db_table,
            new_model._meta.db_table)
        for related_object in old_model._meta.related_objects:
            if related_object.related_model == old_model:
                model = new_model
                related_key = app_label, self.new_name_lower
            else:
                model = related_object.related_model
                related_key = (related_object.related_model._meta.app_label,
                    related_object.related_model._meta.model_name)
            to_field = to_state.apps.get_model(*related_key)._meta.get_field(
                related_object.field.name)
            schema_editor.alter_field(model, related_object.field, to_field)
        fields = zip(old_model._meta.local_many_to_many, new_model._meta.
            local_many_to_many)
        for old_field, new_field in fields:
            if (new_field.model == new_field.related_model or not new_field
                .remote_field.through._meta.auto_created):
                continue
            old_m2m_model = old_field.remote_field.through
            new_m2m_model = new_field.remote_field.through
            schema_editor.alter_db_table(new_m2m_model, old_m2m_model._meta
                .db_table, new_m2m_model._meta.db_table)
            schema_editor.alter_field(new_m2m_model, old_m2m_model._meta.
                get_field(old_model._meta.model_name), new_m2m_model._meta.
                get_field(new_model._meta.model_name))
