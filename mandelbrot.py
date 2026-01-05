import numpy as np
import matplotlib.pyplot as plt

def mandelbrot(c, max_iter):
    z = 0
    for n in range(max_iter):
        if abs(z) > 2:
            return n
        z = z*z + c
    return max_iter

def mandelbrot_set(xmin, xmax, ymin, ymax, width, height, max_iter):
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)
    img = np.empty((height, width))
    
    for i in range(height):
        for j in range(width):
            img[i,j] = mandelbrot(x[j] + 1j*y[i], max_iter)
    
    return img

# Parameters
xmin, xmax = -2.0, 1.0
ymin, ymax = -1.5, 1.5
width, height = 400, 300  # Reduced for speed
max_iter = 50

# Generate and save
img = mandelbrot_set(xmin, xmax, ymin, ymax, width, height, max_iter)
plt.imshow(img, extent=(xmin, xmax, ymin, ymax), cmap='hot')
plt.colorbar()
plt.title('Mandelbrot Set')
plt.savefig('mandelbrot.png')
print("Saved as mandelbrot.png")
