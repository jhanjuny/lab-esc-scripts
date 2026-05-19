"""""
press p to increase point size."""
from vedo import *

N = 1000000

x = np.random.rand(N)
y = np.random.rand(N)
z = np.random.rand(N)
RGBA = np.c_[x*255, y*255, z*255, y*255]
print(RGBA)
pts = np.array([x,y,z]).T
print(pts.shape)
pts = Points(pts).point_size(1)
pts.pointcolors = RGBA

# use mouse to zoom, press r to reset
show(pts, __doc__, axes=1).close()