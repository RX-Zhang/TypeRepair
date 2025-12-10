def __getstate__(self):
    state = super().__getstate__()
    state.pop('canvas')
    state['_cachedRenderer'] = None
    state['__mpl_version__'] = mpl.__version__
    from matplotlib import _pylab_helpers
    if self.canvas.manager in _pylab_helpers.Gcf.figs.values():
        state['_restore_to_pylab'] = True
    return state