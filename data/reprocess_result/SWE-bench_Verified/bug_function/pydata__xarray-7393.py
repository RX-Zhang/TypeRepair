def __init__(self, array: pd.MultiIndex, dtype: DTypeLike=None, level: (str |
    None)=None):
    super().__init__(array, dtype)
    self.level = level