@staticmethod
def _convert_dx(dx, x0, xconv, convert):
    """
        Small helper to do logic of width conversion flexibly.

        *dx* and *x0* have units, but *xconv* has already been converted
        to unitless (and is an ndarray).  This allows the *dx* to have units
        that are different from *x0*, but are still accepted by the
        ``__add__`` operator of *x0*.
        """
    assert type(xconv) is np.ndarray
    if xconv.size == 0:
        return convert(dx)
    try:
        try:
            x0 = cbook._safe_first_finite(x0)
        except (TypeError, IndexError, KeyError):
            pass
        try:
            x = cbook._safe_first_finite(xconv)
        except (TypeError, IndexError, KeyError):
            x = xconv
        delist = False
        if not np.iterable(dx):
            dx = [dx]
            delist = True
        dx = [(convert(x0 + ddx) - x) for ddx in dx]
        if delist:
            dx = dx[0]
    except (ValueError, TypeError, AttributeError):
        dx = convert(dx)
    return dx