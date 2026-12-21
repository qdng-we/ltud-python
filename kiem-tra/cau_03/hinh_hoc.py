import math
def la_hinh_thang_can(a, b, c):
    if a > b > 0 and c > (a - b) / 2:
        return True
    else:
        return False
    
def tinh_hinh_thang_can(a, b, c):
    chu_vi=a + b + 2*c
    do_cao= math.sqrt(c*c-((a-b)/2)**2)
    dien_tich=(a+b)*do_cao/2
    return chu_vi,dien_tich

