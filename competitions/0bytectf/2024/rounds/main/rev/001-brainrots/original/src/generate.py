flag = '0byteCTF{3l_s1gm4_m3w1n9_+10000_4ur4_1d2f050f33}'

keys = [[367,780,426],
        [867,678,526],
        [152,213,962]]

ciphers = []

for i in range(len(flag)):
    # print("Huruf",ord(flag[i]))
    cipher = ord(flag[i])
    for j in range(3):
        for k in range(3):
            if((i % 3) == 0 and j == k):
                key = keys[j][k]
                salt = keys[k][j]
                # print("matiks[{0}][{1}]={2}".format(j,k,keys[j][k]))
                cipher = (cipher + salt) ^ key
            elif ((i % 3) == 1 and j-k <= -1 and j!=k):
                key = keys[j][k]
                salt = keys[k][j]
                cipher = (cipher - salt) ^ key
                # print("matiks[{0}][{1}]={2}".format(j,k,keys[j][k]))
            elif((i % 3) == 2 and j-k >= 1 and j!=k):
                key = keys[j][k]
                salt = keys[k][j]
                cipher = (cipher * (salt >> 8)) ^ key
                # print("matiks[{0}][{1}]={2}".format(j,k,keys[j][k]))
    ciphers.append(cipher)

print(ciphers)