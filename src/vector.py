"""Contains useful methods for manipulating numpy arrays as vectors."""

import numpy as np
from numpy.typing import Array1D


def magnitude(vector: Array1D) -> float:
	"""Return the scalar length of the vector."""
	return np.linalg.norm(vector)


def normalized(vector: Array1D) -> Array1D[np.float64]:
	"""Return a new vector with the same direction but with a length of 1 or 0."""
	mag = magnitude(vector)
	return vector / mag if mag != 0 else vector
