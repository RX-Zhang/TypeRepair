@artist.allow_rasterization
def draw(self, renderer):
    if not self.get_visible():
        return
    with cbook._setattr_cm(self, _dash_pattern=(0, self._dash_pattern[1])
        ), self._bind_draw_path_function(renderer) as draw_path:
        path = self.get_path()
        transform = self.get_transform()
        tpath = transform.transform_path_non_affine(path)
        affine = transform.get_affine()
        draw_path(tpath, affine, self._facecolor if self._facecolor[3] else
            None)