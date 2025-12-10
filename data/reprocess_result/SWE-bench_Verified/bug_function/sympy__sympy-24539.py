def set_ring(self, new_ring):
    if self.ring == new_ring:
        return self
    elif self.ring.symbols != new_ring.symbols:
        terms = list(zip(*_dict_reorder(self, self.ring.symbols, new_ring.
            symbols)))
        return new_ring.from_terms(terms, self.ring.domain)
    else:
        return new_ring.from_dict(self, self.ring.domain)