import xarray as xr
import numpy as np
import plotly.graph_objects as go
name=input('file_name [ibw]=')
data_ibw=xr.open_dataarray(r'C:\Users\j9038\OneDrive\바탕 화면\URP\analsis data/%s' %(name))
# data_pxp=xr.open_datatree(r'C:\Users\j9038\OneDrive\바탕 화면\URP\analsis data\chunkCube001_3DEk.pxp')
new_data_ibw=data_ibw.rename({'Energy [eV]':'energy'})
# print(new_data_ibw)
# print(data_ibw.dims)


# === 데이터 불러오기 ===
name = input('file_name [txt]= ')
data = np.loadtxt(name, delimiter='\t')
print(data.shape)


#===데이터 축으로 발췌
energy=new_data_ibw.isel(energy=slice(None))
X=data_ibw.isel(X=slice(None))
Y=data_ibw.isel(Y=slice(None))

energy_vals=new_data_ibw.coords['energy'].values
X_coords=new_data_ibw.coords['X'].values
Y_coords=new_data_ibw.coords['Y'].values    
#print(len(energy_vals),len(X_coords),len(Y_coords))

# === 기본 정보 입력 ===
col=len(X_coords)
rows=len(energy_vals)
layer=len(Y_coords)
split_data = np.vsplit(data, layer)


# 3D volume 배열로 재구성 (E, kx, ky) → (z, x, y)
volume_data = np.zeros((rows, col, layer))
for k in range(layer):
    volume_data[:, :, k] = split_data[k] 


# slicing 또는 sampling을 사용하여 데이터 축소
reduced_value=int(input('what value do you want to set as the reduced value?='))
volume_data_reduced = volume_data[::reduced_value, ::reduced_value, ::reduced_value]  
z_reduced = energy_vals[::reduced_value]
x_reduced = X_coords[::reduced_value]
y_reduced = Y_coords[::reduced_value]

print(len(z_reduced), len(x_reduced), len(y_reduced))

Z, Y, X = np.meshgrid(z_reduced, y_reduced, x_reduced, indexing='ij')


# 1D로 평탄화
X_flat = X.flatten()
Y_flat = Y.flatten()
Z_flat = Z.flatten()
intensity_flat = volume_data_reduced.flatten()
#for i in range(len(intensity_flat)):
#    if intensity_flat[i]>=2000:
#        intensity_flat[i]=0

print(X_flat.shape,Y_flat.shape,Z_flat.shape)
max=float(input('set intensity max='))
min=float(input('set intensity min='))

# === Plotly Volume Plot ===
fig = go.Figure(data=go.Volume(
    x=X_flat,
    y=Y_flat,
    z=Z_flat,
    value=intensity_flat,
    opacity=0.3,
    surface_count=20,
    colorscale='Jet',
    cmin=min,
    cmax=max,
    colorbar=dict(
        title='intensity',
        ticks='outside'
    )
))

fig.update_layout(
    scene=dict(
        xaxis_title=r'kx [Å<sup>-1</sup>]',
        yaxis_title=r'ky [Å<sup>-1</sup>]',
        zaxis_title='E [eV]'
    ),
    margin=dict(l=0, r=0, b=0, t=40)
)

fig.show()