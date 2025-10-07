from topoflow.framework import emeli
from topoflow import main

cfg_directory = '/home/farshid.rahmani/basins/MountRainierGlacier/Test1_2013-03_to_2014-03_aorc_cfg/'

# Run this cell to run the model
cfg_prefix    = 'Test1'
cfg_dir = cfg_directory
main.run_model(cfg_prefix=cfg_prefix, cfg_directory=cfg_dir,
               time_interp_method='Linear')