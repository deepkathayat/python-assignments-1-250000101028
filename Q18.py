# Q18: Calculate the volume of a cube and a cuboid
side = float(input("Enter side of cube: "))
cube_volume = side ** 3
print(f"Volume of Cube: {cube_volume}")

length = float(input("Enter length of cuboid: "))
breadth = float(input("Enter breadth of cuboid: "))
height = float(input("Enter height of cuboid: "))
cuboid_volume = length * breadth * height
print(f"Volume of Cuboid: {cuboid_volume}")
