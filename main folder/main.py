from graphic.rectangle import area as ra,perimeter as rp
from graphic.circle import area as ca,circumference as cp
from graphic.graphics_3d.sphere import surface_area as sa,volume as sp
from graphic.graphics_3d.cuboid import  surface_area as cua,volume as cup

print("\nrectangle area:",ra(10,5))
print("rectangle perimeter:",rp(10,5))

print("\n circle area:",ca(7))
print("circumferenece:",cp(7))

print("\nsphere area:",sa(5))
print("sphere volume:",sp(5))

print("\ncuboid area:",cua(2,3,4))
print("cuboid volume:",cup(2,3,4))


