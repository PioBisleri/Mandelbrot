
---

# 🌀 Mandelbrot Set Visualizer

A lightweight Python script to generate and visualize the famous **Mandelbrot Set** — a stunning fractal arising from a simple iterative equation:  
**zₙ₊₁ = zₙ² + c**

Perfect for learning complex numbers, numerical computation, and matplotlib plotting.

![Mandelbrot Set](mandelbrot.png)

> ✅ *Example output (400×300, 50 iterations)*

---

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- `numpy`
- `matplotlib`

Install dependencies:
```bash
pip install numpy matplotlib
```

### Run
```bash
python mandelbrot.py
```
→ Generates `mandelbrot.png` in the current directory.

---

## 🔍 How It Works

1. **`mandelbrot(c, max_iter)`**  
   Computes how many iterations it takes for the sequence `z = z² + c` (starting at `z = 0`) to escape the circle of radius 2.  
   Returns early if `|z| > 2` — points that escape are *not* in the set.

2. **`mandelbrot_set(...)`**  
   Builds a 2D grid of complex numbers `c = x + i·y`, evaluates each with the above function, and returns an image array.

3. **Plotting**  
   Uses `matplotlib` with the `'hot'` colormap for a classic fiery look.

---

## ⚙️ Customize It!

Modify these parameters in the script to explore deeper:

| Parameter | Default | Description |
|---------|---------|-------------|
| `xmin`, `xmax` | `-2.0`, `1.0` | Horizontal (real) bounds |
| `ymin`, `ymax` | `-1.5`, `1.5` | Vertical (imaginary) bounds |
| `width`, `height` | `400`, `300` | Image resolution |
| `max_iter` | `50` | Max iterations per point (↑ = more detail, slower) |

💡 Try zooming in!  
Example (seahorse valley):  
```python
xmin, xmax = -0.75, -0.74
ymin, ymax = 0.1, 0.11
width, height = 800, 600
max_iter = 200
```

---

## 📦 Possible Enhancements (ideas for your next commit!)

- [ ] Add interactive zoom with mouse clicks (`matplotlib` events)
- [ ] Use `numba` or `multiprocessing` to speed up rendering
- [ ] Export high-res PNGs or animations (zoom flythroughs!)
- [ ] Add Julia set mode (`c` fixed, vary `z₀`)
- [ ] GUI with sliders (e.g., `ipywidgets` or `tkinter`)

> 🎯 *Built by [PioBisleri](https://github.com/PioBisleri) — for learners, tinkerers, and fractal fans.*

---
