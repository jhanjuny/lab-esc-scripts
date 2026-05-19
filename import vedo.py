import vedo
from vedo import Sphere, show
# s=Sphere()
# s.color('cyan').wireframe(False).lighting('glossy')
# show(s, axes=1)

import numpy as np
from vedo import Points, show

pts = np.random.rand(1000, 3) * 10
print(pts.shape)
cloud = Points(pts).cmap("coolwarm", pts[:, 2])

show(cloud, axes=1)

# from vedo import Volume, dataurl, show

# vol = Volume(dataurl + "embryo.slc")  # 샘플 데이터
# vol.cmap("bone").alpha([0, 0.2, 0.5, 0.8, 1])  # 투명도 맵핑

# show(vol, axes=1)
