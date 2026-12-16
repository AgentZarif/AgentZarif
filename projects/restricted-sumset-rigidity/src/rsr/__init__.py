"""Restricted Sumset Rigidity research code."""

from .core import (
    RSRInputError,
    affine_image,
    canonical_affine_representative,
    complement_duality_check,
    enumerate_extremal_affine_classes,
    is_affine_arithmetic_progression,
    is_prime,
    restricted_sumset,
    subset_sum_witnesses,
)

__all__ = [
    "RSRInputError",
    "affine_image",
    "canonical_affine_representative",
    "complement_duality_check",
    "enumerate_extremal_affine_classes",
    "is_affine_arithmetic_progression",
    "is_prime",
    "restricted_sumset",
    "subset_sum_witnesses",
]
