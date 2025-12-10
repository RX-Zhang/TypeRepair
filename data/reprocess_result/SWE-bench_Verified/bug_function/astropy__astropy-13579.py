def pixel_to_world_values(self, *pixel_arrays):
    world_arrays = self._pixel_to_world_values_all(*pixel_arrays)
    if isinstance(world_arrays, np.ndarray) and not world_arrays.shape:
        return world_arrays
    if self._wcs.world_n_dim > 1:
        world_arrays = [world_arrays[iw] for iw in self._world_keep]
        if self.world_n_dim == 1:
            world_arrays = world_arrays[0]
    return world_arrays