import netCDF4 as nc

# 打开NC文件
file_path = r"E:\1Adata\SentinelSD\SDDATA\High_Mountain_Asia\snd_20160801.nc"
data = nc.Dataset(file_path, 'r')

# 查看文件信息
print("文件格式:", data.file_format)
print("变量列表:", list(data.variables.keys()))
print("维度信息:", list(data.dimensions.keys()))

# 关闭文件
data.close()
