"""Minimal mathutils.Vector stand-in so director/camera_plan.py can be evaluated without Blender (sound timing only)."""
import math
class Vector:
    def __init__(s, v=(0, 0, 0)): s._v = [float(a) for a in v]
    x = property(lambda s: s._v[0], lambda s, a: s._v.__setitem__(0, float(a)))
    y = property(lambda s: s._v[1], lambda s, a: s._v.__setitem__(1, float(a)))
    z = property(lambda s: s._v[2], lambda s, a: s._v.__setitem__(2, float(a)))
    def __iter__(s): return iter(s._v)
    def __len__(s): return len(s._v)
    def __getitem__(s, i): return s._v[i]
    def __setitem__(s, i, a): s._v[i] = float(a)
    def copy(s): return Vector(s._v)
    def __add__(s, o): return Vector([a + b for a, b in zip(s._v, o)])
    __radd__ = __add__
    def __sub__(s, o): return Vector([a - b for a, b in zip(s._v, o)])
    def __rsub__(s, o): return Vector([b - a for a, b in zip(s._v, o)])
    def __neg__(s): return Vector([-a for a in s._v])
    def __mul__(s, k):
        if isinstance(k, Vector): return sum(a * b for a, b in zip(s._v, k))
        return Vector([a * k for a in s._v])
    __rmul__ = __mul__
    def __truediv__(s, k): return Vector([a / k for a in s._v])
    def __matmul__(s, o): return s.dot(o)
    @property
    def length(s): return math.sqrt(sum(a * a for a in s._v))
    @property
    def length_squared(s): return sum(a * a for a in s._v)
    def normalize(s):
        L = s.length or 1.0; s._v = [a / L for a in s._v]
    def normalized(s):
        v = s.copy(); v.normalize(); return v
    def dot(s, o): return sum(a * b for a, b in zip(s._v, o))
    def cross(s, o):
        a, b = s._v, list(o); return Vector((a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]))
    def lerp(s, o, t): return s + (Vector(o) - s) * t
    def to_tuple(s, *a): return tuple(s._v)
    @property
    def xy(s): return Vector(s._v[:2])
    def __repr__(s): return 'Vector(%s)' % (s._v,)
class Matrix: pass
class Euler:
    def __init__(s, v=(0, 0, 0), order='XYZ'): s._v = list(v)
