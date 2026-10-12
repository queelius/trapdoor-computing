"""Concrete backends; optional dependencies remain lazy."""
from .reference import ReferenceBackend
from .phf import PhfBackend
from .gf2 import SpanOutputLaw, gf2_basis, gf2_rank, idealized_output_law
from .ribbon import RibbonBackend

__all__ = ['ReferenceBackend', 'PhfBackend', 'RibbonBackend', 'SpanOutputLaw', 'gf2_basis', 'gf2_rank', 'idealized_output_law']
