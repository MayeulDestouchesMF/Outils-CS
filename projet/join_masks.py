"""
Department masks are made of sub-masks at sub-department level.
This demonstrates how masks can be combined into a single mask
at department level.
"""

import matplotlib.pyplot as plt
import xarray as xr

xr.set_options(keep_attrs=True)
datadir = "/home/newton/horsenm/destouchesm/COURS_CS/data/"
ds = xr.open_dataset(datadir + "arome_forecast_2024100900.nc")
mask = xr.open_dataset(datadir + "masks/Sympo/sympo_31.nc")["eurw1s100"]
mask = mask.rename(
    {"latitude_eurw1s100": "latitude", "longitude_eurw1s100": "longitude"}
)

# Mask dataset with mask of all subzones
masked_ds = ds * mask.max("id")

masked_data_array = masked_ds["t2m"].isel(time=0)
masked_data_array.plot()
plt.show()
