import numpy as np

X = np.array([
    [ 1,  2,  3,  4],
    [ 5,  6,  7,  8],
    [ 9, 10, 11, 12],
    [13, 14, 15, 16]
])

#=================== LEVEL 1 – CƠ BẢN (PHẢI LÀM ĐƯỢC)

# Lay hang thu 2 output: 5,6,7,8
# print(X[1,:])

# Lay cot thu 3 output: 3, 7, 11, 15
# print(X[:,2])

# Lay phan tu so 11 output: 11
# print(X[2,2])



#=================== LEVEL 2 – SUB-MATRIX (RẤT HAY DÙNG TRONG ML)

# Lấy ma trận con 2x2 ở góc trên bên trái
# print(X[0:2,0:2])

# Lấy ma trận con 2x3 ở giữa
# print(X[1:3,1:4])

# Lấy toàn bộ 2 hàng cuối
# print(X[2:,:])



#=================== LEVEL 3 – SLICING KIỂU ML (ĂN ĐIỂM)

#Lấy toàn bộ cột trừ cột đầu
# print(X[:,1:])

# Lấy các phần tử chẵn theo cột
# print(X[0:4,0:3:2])

#Lấy đường chéo chính trong ma trận
# print(np.diag(X))

#================== LEVEL 4 – HIỂU THẬT SỰ (RẤT QUAN TRỌNG)

#Chuẩn hoá từng cột (KHÔNG DÙNG LOOP)
Mean = X.mean(axis=0)
std  = X.std(axis=0)
Target = (X-Mean)/std
# X_std = (X - X.mean(axis=0)) / X.std(axis=0)

print(Target)
# print(X)
