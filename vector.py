"""This file contains the most important vector operations that are going to be used in the other files"""

import numpy as np
from dataclasses import dataclass

@dataclass
class Vettore:
    """3D vector whose arguments are its coordinates"""
    x: float
    y: float
    z: float

    @property
    def array(self) -> np.ndarray: 
        """Converts a vector into a numpy array"""
        return np.array([self.x,self.y,self.z])

    def __mul__(self, scalar: float) -> "Vettore":
        return Vettore(self.x*scalar, self.y*scalar, self.z*scalar)
    
    def __rmul__(self, scalar: float) -> "Vettore":
        return self.__mul__(scalar)
    
    def __truediv__(self,scalar: float) -> "Vettore":
        return Vettore(self.x/scalar,self.y/scalar,self.z/scalar)
    
    def __add__(self, other: "Vettore") -> "Vettore":
        return Vettore(self.x+other.x, self.y+other.y, self.z+other.z)
    
    def __sub__(self, other: "Vettore") -> "Vettore":
        return Vettore(self.x-other.x, self.y-other.y, self.z-other.z)
    
    def dot(self,other: "Vettore") -> float:
        """Calculates the dot product between two vectors"""
        return np.dot(self.array,other.array)  
    
    @property
    def norm(self) -> float:
        """Calculates the norm of a vector"""
        return np.sqrt(np.dot(self.array,self.array))
    
    def cross(self,other: "Vettore") ->"Vettore" :
        """Calculates the cross-product between two vectors"""
        crossvec=np.cross(self.array,other.array)
        return Vettore(crossvec[0],crossvec[1],crossvec[2])
    
    def angle(self,other: "Vettore") -> float:
        """Calculates the angle between two vectors"""
        return np.arccos(np.clip(self.dot(other) / (self.norm * other.norm), -1.0, 1.0))
    
    @property
    def unit(self) ->"Vettore":
        """Calculates the unit vector"""
        return self/self.norm
    
    def __neg__(self) -> "Vettore":
        """Calculates the opposite of the vector"""
        return Vettore(-self.x,-self.y,-self.z)
    
    def __str__(self) -> str:
        return f"Component x:{self.x}\nComponent y:{self.y}\nComponent z:{self.z}\n"
    

