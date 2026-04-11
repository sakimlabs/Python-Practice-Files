# এই pattern print করুন:
# 1
# 12
# 123
# 1234
# 12345
# for k in range(1,2):
#     print(k)

for i in range (1,6):
    st = ""
    for j in range(1,i+1):
        st += str(j)
    print(st)

