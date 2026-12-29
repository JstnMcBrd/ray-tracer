"""Classes to define the properties and behaviors of rays."""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from numpy.typing import Array1D

from vector import magnitude

if TYPE_CHECKING:
	# Importing at runtime would cause a circular import
	from objects import Object


class Ray:
	"""Represents a semi-infinite line."""

	origin: Array1D[np.float64]
	direction: Array1D[np.float64]

	def __init__(
		self, origin: Array1D[np.float64], direction: Array1D[np.float64]
	) -> None:
		"""Initialize an instance of Ray."""
		self.origin = origin
		self.direction = direction


class RayCollision:
	"""Contains information about the collision of a ray with an object."""

	obj: Object
	ray: Ray
	position: Array1D[np.float64]
	distance: float

	def __init__(self, obj: Object, ray: Ray, position: Array1D[np.float64]) -> None:
		"""Initialize an instance of RayCollision."""
		self.obj = obj
		self.ray = ray
		self.position = position

		self.distance = magnitude(self.position - ray.origin)
