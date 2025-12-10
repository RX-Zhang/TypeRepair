def __array_ufunc__(self, function, method, *inputs, **kwargs):
    """Wrap numpy ufuncs, taking care of units.

        Parameters
        ----------
        function : callable
            ufunc to wrap.
        method : str
            Ufunc method: ``__call__``, ``at``, ``reduce``, etc.
        inputs : tuple
            Input arrays.
        kwargs : keyword arguments
            As passed on, with ``out`` containing possible quantity output.

        Returns
        -------
        result : `~astropy.units.Quantity`
            Results of the ufunc, with the unit set properly.
        """
    # Check if all inputs are Quantity, ndarray, or Column (or subclasses that Quantity can handle),
    # else return NotImplemented to allow reflected or other operations to be tried.
    try:
        from astropy.table import Column
    except ImportError:
        Column = ()

    valid_types = (type(self), np.ndarray, Column)
    if not all(isinstance(inp, valid_types) or inp is None for inp in inputs):
        return NotImplemented

    converters, unit = converters_and_unit(function, method, *inputs)
    out = kwargs.get('out', None)
    if out is not None:
        if function.nout == 1:
            out = out[0]
        out_array = check_output(out, unit, inputs, function=function)
        kwargs['out'] = (out_array,) if function.nout == 1 else out_array
    if method == 'reduce' and 'initial' in kwargs and unit is not None:
        try:
            kwargs['initial'] = self._to_own_unit(kwargs['initial'],
                                                 check_precision=False, unit=unit)
        except Exception:
            # If conversion fails, return NotImplemented to allow fallback
            return NotImplemented
    arrays = []
    for input_, converter in zip(inputs, converters):
        input_ = getattr(input_, 'value', input_)
        try:
            arrays.append(converter(input_) if converter else input_)
        except Exception:
            # If conversion fails, return NotImplemented to allow fallback
            return NotImplemented
    result = super().__array_ufunc__(function, method, *arrays, **kwargs)
    if unit is None or result is None or result is NotImplemented:
        return result
    return self._result_as_quantity(result, unit, out)
