import numpy as np
import mne

# loading inbuilt databases
sample_data_folder = mne.datasets.sample.data_path()
#creating full path
sample_data_raw_file = (sample_data_folder / "MEG" / "sample" / "sample_audvis_filt-0-40_raw.fif"
)
# creating an object with variable name raw
raw = mne.io.read_raw_fif(sample_data_raw_file, preload=True)
# preload is true for faster processing 
print("\nRaw Data Info:")
print(raw)