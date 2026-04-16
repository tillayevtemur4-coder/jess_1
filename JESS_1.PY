def AddLeftDigit(son, raqam):
    # Sonni matnga o'girib, chapiga raqamni qo'shib, yana songa qaytaramiz
    yangi_son = str(raqam) + str(son)
    return int(yangi_son)

# Sinov
K = 450
R = 8
K = AddLeftDigit(K, R)
print(f"Natija: {K}") # 8450 chiqadi