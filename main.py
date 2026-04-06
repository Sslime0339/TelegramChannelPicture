
import numpy as np
import matplotlib.pyplot as plt


from fu import createPictureWAY


arrColor = [
    ['#7908AA', '#03899C', '#FF7A00'],
    ["#9FEE00", '#FF9F00', '#1531AE'],
    ['#FF8900', '#2A17B1', '#14D100'],
    ['#1049A9', '#FFF800', '#F60018'],
    ['#4F10AD', '#D0006E', '#0D4DA8'],
    ['#1049A9', '#530FAD', '#00BB3F']
]


for i in range(len(arrColor)):
    color = arrColor[i]

    createPictureWAY(f"picF{i}", show=False, color=color, creatLegent=False)
    createPictureWAY(f"picT{i}", show=False, color=color, creatLegent=True)

