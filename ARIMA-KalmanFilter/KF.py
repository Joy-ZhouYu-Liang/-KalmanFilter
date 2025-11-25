import numpy as np
data_file = open('book1.csv','r')
data_list = data_file.readlines()
data_file.close()
input_array = np.asarray(data_list,dtype=float).reshape((239,1))#将输入数据处理为列向量
#print(input_array[(1,0)])

#状态空间
A = np.array([[0.856,0.139],
              [1,0]])
B = np.array([[1],
              [0]])*4591.060
P = np.array([[1,0],
              [0,1]])#初始协方差矩阵
# Q = np.array([[0.001,0],
#               [0,0.001]])#过程噪声协方差矩阵
Q = 0.000001
# R = np.array([[0.001,0],
#               [0,0.001]])#观测噪声协方差矩阵
R = 0.000001
H = np.array([[1,0]])
I = np.array([[1,0],
              [0,1]])#定义单位矩阵
#print(H)
#卡尔曼滤波
x = np.array([[input_array[(1,0)],input_array[(0,0)]]]).T#初始值
x_check = np.zeros(236)
for i in range(236):

    x = np.dot(A,x)
    P = np.dot(np.dot(A,P),(A.T))+Q
    S = np.dot(np.dot(H,P),H.T)+R
    K_frac = np.linalg.inv(S)#卡尔曼增益的分母
    K = np.dot(np.dot(P,H.T),K_frac)
    z = input_array[((i+2,0))]
    x = x+np.dot(K,(z-np.dot(H,x)))#更新x
    x_check[i] = x[(0,0)]
    P = np.dot((I-np.dot(K,H)),P)#更新P

print(x_check)
np.savetxt('KalmanFilter.csv',x_check,delimiter=',')#保存到csv文件