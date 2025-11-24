import imageio.v3 as gif

filenames = [f'{i}.png' for i in range(1, 34)]
images = []

for filename in filenames:
    images.append(gif.imread(filename))
    
gif.imwrite('My Bini.gif', images, duration = 200, loop = 0)