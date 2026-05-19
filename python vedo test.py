import numpy as np
import plotly.graph_objects as go


# === 데이터 불러오기 ===
name = input('file_name= ')
data = np.loadtxt(name, delimiter='\t')
print(data.shape)

# === 기본 정보 입력 ===
col=768
rows=596
layer=16
split_data = np.vsplit(data, layer)

# 3D volume 배열로 재구성 (E, kx, ky) → (z, x, y)
volume_data = np.zeros((rows, col, layer))
for k in range(layer):
    volume_data[:, :, k] = split_data[k]  # shape: (rows, col)

# === 좌표 설정 ===
rows_start = 95.0232
rows_delta = 0.001635
z = np.linspace(rows_start, rows_start + rows_delta * (rows - 1), rows)

col_start = -2.54255 
col_delta = 0.00586503
x = np.linspace(col_start, col_start + col_delta * (col - 1), col)

layer_start = -0.6211 
layer_delta = 0.0826488
y = np.linspace(layer_start, layer_start + layer_delta * (layer - 1), layer)

# slicing 또는 sampling을 사용하여 데이터 축소
reduced_value=int(input('what value do you want to set as the reduced value?='))
volume_data_reduced = volume_data[::reduced_value, ::reduced_value, ::reduced_value]  
z_reduced = z[::reduced_value]
x_reduced = x[::reduced_value]
y_reduced = y[::reduced_value]

print(len(z_reduced), len(x_reduced), len(y_reduced))

Z, Y, X = np.meshgrid(z_reduced, y_reduced, x_reduced, indexing='ij')

# 1D로 평탄화
X_flat = X.flatten()
Y_flat = Y.flatten()
Z_flat = Z.flatten()
intensity_flat = volume_data_reduced.flatten()

fig=go.Figure(data=go.Isosurface(
    x=X_flat,
    y=Y_flat,
    z=Z_flat,
    value=intensity_flat,
    opacity=0.3,
    colorscale='Jet',
    isomin=0,
    isomax=100,
    colorbar=dict(
        title='intensity',
        ticks='outside'
    )
))

fig.update_layout(
    scene=dict(
        xaxis_title=r'kx [Å<sup>-1</sup>]',
        yaxis_title=r'ky [Å<sup>-1</sup>]',
        zaxis_title='E'
    ),
    margin=dict(l=0, r=0, b=0, t=40)
)
fig.show()