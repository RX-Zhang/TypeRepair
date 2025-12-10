def reduce(self, operation, app_label):
    return super().reduce(operation, app_label
        ) or not operation.references_model(self.name, app_label)