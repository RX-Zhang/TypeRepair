def http_method_not_allowed(self, request, *args, **kwargs):
    logger.warning('Method Not Allowed (%s): %s', request.method, request.
        path, extra={'status_code': 405, 'request': request})
    return HttpResponseNotAllowed(self._allowed_methods())