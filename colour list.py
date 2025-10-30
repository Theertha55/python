color = input("enter color names:")
color_list = color.split(",")
color_list = [c.strip() for c in color_list]
print("frist color:",color_list[0])
print("last color:",color_list[-1])