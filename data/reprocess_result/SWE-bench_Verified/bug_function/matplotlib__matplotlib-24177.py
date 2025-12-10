def _update_patch_limits(self, patch):
    """Update the data limits for the given patch."""
    if isinstance(patch, mpatches.Rectangle) and (not patch.get_width() and
        not patch.get_height()):
        return
    p = patch.get_path()
    vertices = []
    for curve, code in p.iter_bezier():
        _, dzeros = curve.axis_aligned_extrema()
        vertices.append(curve([0, *dzeros, 1]))
    if len(vertices):
        vertices = np.row_stack(vertices)
    patch_trf = patch.get_transform()
    updatex, updatey = patch_trf.contains_branch_seperately(self.transData)
    if not (updatex or updatey):
        return
    if self.name != 'rectilinear':
        if updatex and patch_trf == self.get_yaxis_transform():
            updatex = False
        if updatey and patch_trf == self.get_xaxis_transform():
            updatey = False
    trf_to_data = patch_trf - self.transData
    xys = trf_to_data.transform(vertices)
    self.update_datalim(xys, updatex=updatex, updatey=updatey)