def read(self, location: Tuple[str, int]=None) ->Tuple[str, int]:
    if 'diff' in self.options:
        lines = self.show_diff()
    else:
        filters = [self.pyobject_filter, self.start_filter, self.end_filter,
            self.lines_filter, self.prepend_filter, self.append_filter,
            self.dedent_filter]
        lines = self.read_file(self.filename, location=location)
        for func in filters:
            lines = func(lines, location=location)
    return ''.join(lines), len(lines)