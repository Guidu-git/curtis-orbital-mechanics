import pytest
from vector import Vettore
import numpy as np

class TestVettore():

    def setup_method(self):
        self.v1=Vettore(1,0,0)
        self.v2=Vettore(0,1,0)

    def test_mul(self):
        assert 2*self.v1 == Vettore(2,0,0)

    def test_rmul(self):
          assert self.v1*2 == Vettore(2,0,0)
    
    def test_div(self):
        assert self.v1 / 2 == Vettore(0.5, 0, 0)

    def test_add(self):
        assert self.v1+self.v2== Vettore(1,1,0)

    def test_sub(self):
        assert self.v1-self.v2 == Vettore(1,-1,0)

    def test_dot(self):
        assert self.v1.dot(self.v2) == 0

    def test_norm(self):
        assert self.v1.norm == pytest.approx(1)

    def test_crossproduct(self):
        assert self.v1.cross(self.v2) == Vettore(0,0,1)

    def test_angle_perp(self):
        assert np.rad2deg(self.v1.angle(self.v2)) == pytest.approx(90)

    def test_angle_par(self):
        assert np.rad2deg(self.v1.angle(self.v1)) == pytest.approx(0)

    def test_unit(self):
        assert self.v1.unit.norm == pytest.approx(1)

    def test_neg(self):
        assert -self.v1 == Vettore (-1,0,0)

    
if __name__ == "__main__":
    pytest.main()
#pytest ClasseVettore_Test.py -v