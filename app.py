#Input
try :    
    suhu = float(input("Inputkan Besaran Suhu :"))
except ValueError as e :
    print("error :", e)
    exit()
format_suhu = input("Format suhu (c/f/k) :").lower()
konversiSuhuInput = input("Konversi suhu (c/f/k) :").lower()
hasil = ""

#Proses

# x adalah suhu
# y adalah format suhu
# z adalah konversi suhu
def konversiSuhu(x, y, z):
    global hasil
    # cek kondisi untuk celcius ke fahrenheit
    if y == 'c' and z == 'f':
        f = (9/5) * x + 32
        hasil = f'{f}{z.upper()}'
    # Cek kondisi untuk celcius ke kelvin
    elif y == 'c' and z == 'k':
        k = x + 273.15
        hasil = f'{k}{z.upper()}'
    elif y == 'f' and z == 'c':
        c = (x - 32) * (5/9)
        hasil = f'{c}{z.upper()}'
    elif y == 'f' and z == 'k':
        k = (x - 32) * (5/9) + 273.15
        hasil = f'{k}{z.upper()}'
    elif y == 'k' and z == 'c':
        c = x - 273.15
        hasil = f'{c}{z.upper()}'
    elif y == 'k' and z == 'f':
        f = (x - 273.15) * (9/5) + 32
        hasil = f'{f}{z.upper()}'
    elif y == z:
        hasil = f'{x}{z.upper()}'
    else:
        hasil = "Konversi nilai tidak valid"

# 
if format_suhu == konversiSuhuInput:
    hasil = f'{suhu}{format_suhu.upper()}'
else:
    konversiSuhu(suhu, format_suhu, konversiSuhuInput)

#Output
print(hasil)
