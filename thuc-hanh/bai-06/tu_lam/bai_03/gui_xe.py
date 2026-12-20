# Viết hàm tinh_phi tại đây.
def tinh_phi(so_gio):
  if so_gio<=0:
    return 0
  elif so_gio < 2:
    return 5000
  else:
    return 5000+((so_gio-1)*2000)