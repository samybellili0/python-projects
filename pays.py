total_day = int(input("how many mony  did you get from work today? \n"))
atay_mount_L = int(input("how many liters of atay did you sold? \n"))

def calculate_atay(nbr_litre: int):
    div  = nbr_litre // 10
    if div == 0:
        div = 1
    return div * 800

def calculate_Letier(nbr: int):
    nbr = total_day - atay
    nbr_T = nbr / 3
    return nbr_T


atay = calculate_atay(atay_mount_L)
letier = calculate_Letier(atay)
print(f"{(atay +letier) / 2}")
