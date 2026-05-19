import numpy as np
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.pyplot as plt

name=input('file_name=')
data=np.loadtxt('%s'%name, delimiter='\t')
print(data.shape)

col=int(input('column='))
rows=int(input('Rows='))
layer=int(input('layer='))

split_data=np.vsplit(data,layer)
print(split_data[3].shape)
#print(split_data[2])

rows_start=float(input('rows_start_point='))
rows_delta=float(input('rows_delta='))
E=[]
for i in range(rows):
    E.append(rows_start+rows_delta*i)
E=np.array(E)
#print(E)

col_start=float(input('columns_start_point='))
col_delta=float(input('columns_delta='))
kx=[]
for i in range(col):
    kx.append(col_start+col_delta*i)
kx=np.array(kx)
#print(kx)

layer_start=float(input('layer_start_point='))
layer_delta=float(input('layer_delta='))
ky=[]
for i in range(layer):
    ky.append(layer_start+layer_delta*i)
ky=np.array(ky)
#print(ky)

kx,ky,E=np.meshgrid(kx,ky,E)
print(E.shape)

fig=plt.figure(figsize=(10,7))
ax=fig.add_subplot(111, projection='3d')
sc=ax.scatter(kx,ky,E, c=E, marker='o', s=1, label='Points', cmap='coolwarm')
plt.colorbar(sc,ax=ax, shrink=0.6,label='E')

ax.legend()
plt.tight_layout()
plt.show()