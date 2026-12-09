"""Hold the drawn exterior toe (ground 2,853.00 ft per C-9; drawn top widths N 12 ft, E 15 ft, S/W none drawn).
Revised: TOB 2,859.90 ft, S top width 6 ft (spillway crest width), exterior 3H:1V, interior s_in, floor 0.5 %."""
import numpy as np
g0, tob0, TOB, bot = 2853.00, 2859.20, 2859.90, 2851.00
Lout = 293 + 15 + 6*(tob0-g0); Wout = 195 + 12 + 6*(tob0-g0)
print('drawn_outer_toe', Lout, Wout, Lout*Wout/43560)
dx = 0.1
for s_in in (4.0, 3.5, 3.0):
    Li = Lout - 6*(TOB-g0) - 15 - 0; Wi = Wout - 6*(TOB-g0) - 12 - 6
    x = np.arange(dx/2, Li, dx); y = np.arange(dx/2, Wi, dx); X, Y = np.meshgrid(x, y)
    d = np.minimum.reduce([X, Li-X, Y, Wi-Y])
    z = np.maximum(TOB - d/s_in, bot + 0.005*np.clip(X - s_in*(TOB-bot), 0, None))
    res = {h: float(np.sum(np.clip(h-z, 0, None))*dx*dx/43560) for h in (2853.0, 2855.0, 2857.0, 2857.91, 2858.5, TOB)}
    print('s_in', s_in, 'inner', Li, Wi, res)
