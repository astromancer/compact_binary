
# third-party
import matplotlib.pyplot as plt
from astropy import units as u

# local
from compact_binary.wd import WhiteDwarf, MagneticWhiteDwarf


# wd = MagneticWhiteDwarf(1.4)
# art, cbar = wd.plot3d()

# plt.show()


wd = MagneticWhiteDwarf(1.4 * u.Msun,
                        bfield=dict(surface_flux=10*u.MG, theta=30, phi=30))
art, cbar = wd.plot3d(bfield=dict(alpha=1))

plt.show()
