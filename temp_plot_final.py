from pathlib import Path

import lightkurve as lk
import pandas as pd
import numpy as np
import seaborn as sns
from astroquery.mast import Catalogs
from lightkurve.periodogram import LombScarglePeriodogram
from matplotlib import pyplot as plt
from ramjet.data_interface.tess_data_interface import initialize_astroquery
from ramjet.photometric_database.tess_ffi_light_curve import TessFfiLightCurve
import matplotlib


initialize_astroquery()

def get_tess_input_catalog_rows_for_tic_ids(tic_ids: list[int]) -> pd.DataFrame:
    tic_data_frame = Catalogs.query_criteria(catalog='TIC', ID=tic_ids).to_pandas()
    return tic_data_frame

def find_TICIDs(path):
    id, sector = TessFfiLightCurve().get_tic_id_and_sector_from_file_path(path)
    return id

def find_period_lk(path_list: list[str]) -> pd.DataFrame:
    results = []
    for path in path_list:
        lc = lk.read(Path(path))
        pg = LombScarglePeriodogram.from_lightcurve(
            lc, minimum_period=0.0138, maximum_period=10
        )
        period = pg.period_at_max_power.value
        results.append({'filename': path, 'period': period})
    return pd.DataFrame(results)

# filename needed for folding light curves and getting the periods - 'infer_result_108_whole.csv'
# test file for running locally - 'infer_result_86_train_data.csv'
def fetch_TICdataframe_in_batches(batch_size=2000):
    dataframe = pd.DataFrame()
    filename = input("Enter the name of the csv file with TIC IDs")
    data = pd.read_csv(filename)#'final_catalog108.csv'
    tic_ids = data['TIC ID'].tolist()
    for i in range(0, len(tic_ids), batch_size):
        batch_tic_ids = tic_ids[i:i+batch_size]
        batch_dataframe = get_tess_input_catalog_rows_for_tic_ids(batch_tic_ids)
        dataframe = pd.concat([dataframe, batch_dataframe], ignore_index=True)
    return dataframe

def fetch_pathdataframe_in_batches(batch_size=400):
    dataframe = pd.DataFrame()
    filename = input("Enter the name of the csv file with lightcurve paths")
    data = pd.read_csv(filename)#'infer_result_86_train_data.csv'
    data['TIC ID'] = data['path'].apply(find_TICIDs)
    data['path'] = data['path'].astype(str)
    data = data.sample(frac=1).reset_index(drop=True)
    paths = data['path'].tolist()
    classes = data['class'].tolist()
    tic_ids = data['TIC ID'].tolist()
    for i in range(0, len(paths), batch_size):
        batch_paths = paths[i:i+batch_size]
        batch_tic_ids = tic_ids[i:i+batch_size]
        batch_classes = classes[i:i+batch_size]
        batch_tic_dataframe = get_tess_input_catalog_rows_for_tic_ids(batch_tic_ids)
        batch_period_dataframe = find_period_lk(batch_paths)
        batch_period_dataframe['class'] = batch_classes
        batch_period_dataframe['TIC ID'] = batch_tic_ids
        batch_tic_dataframe['ID'] = batch_tic_dataframe['ID'].astype(int)
        batch_dataframe = batch_tic_dataframe.merge(batch_period_dataframe, left_on='ID', right_on = 'TIC ID', how='right')
        dataframe = pd.concat([dataframe, batch_dataframe], ignore_index=True)
    return dataframe
# final_catalog108positives.csv
def temp_period_image():
    data = fetch_pathdataframe_in_batches()
    custom_palette = {
        'Delta Scuti': '#1f77b4',
        'RR Lyrae': '#ff7f0e',
        'Eclipsing Binaries': '#2ca02c',
        'Rotation Modulation': '#d62728'
    }
    data = data[data['Teff'] <= 20000]
    data['log period'] = np.log10(data['period'])
    sns.set(style="whitegrid")
    plt.figure(figsize=(12, 6))
    sns.scatterplot(data=data, x='log period',y= 'Teff', hue = 'class', palette=custom_palette)
    plt.title('Period Vs Effective temperature of the objects in the catalog')
    plt.xlabel('log Period')
    plt.ylabel('Effective temperature (K)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("log_period_temp_plot2.png", dpi=300)
    plt.show()

def period_efftemp_class_image():
    data = fetch_pathdataframe_in_batches()
    custom_palette = {
        'Delta Scuti': '#1f77b4',
        'RR Lyrae': '#ff7f0e',
        'Eclipsing Binaries': '#2ca02c',
        'Rotation Modulation': '#d62728'
    }
    data = data[data['Teff'] <= 20000]
    # data['log Teff'] = np.log10(data['Teff'])
    # data['log lum'] = np.log10(data['lum'])
    # data['log period'] = np.log10(data['period'])
    sns.set(style="whitegrid")
    plt.figure(figsize=(12, 6))
    #sns.scatterplot(data=data, x='log period', hue = 'class')
    sns.scatterplot(data=data, x='Teff', y='lum', hue='class', palette=custom_palette)
    #plt.title('Log periods colored by class')
    plt.title('Luminosity vs Effective temperature (HR Diagram)')
    plt.xlabel('Effective temperature (K)')
    plt.ylabel('Luminosity')
    plt.xticks(rotation=45)
    plt.gca().invert_xaxis()
    plt.tight_layout()
    plt.savefig("HR_lum_vs_effT1.png", dpi=300)
    plt.show()

def magnitude_kde_plot():
    data = fetch_pathdataframe_in_batches()
    custom_palette = {
        'Delta Scuti': '#1f77b4',
        'RR Lyrae': '#ff7f0e',
        'Eclipsing Binaries': '#2ca02c',
        'Rotation Modulation': '#d62728'
    }
    data = data[(data['Tmag'] >= 5) & (data['Tmag'] <= 14)]
    sns.set(style="whitegrid")
    plt.figure(figsize=(12, 6))
    #sns.scatterplot(data=data, x='log period', hue = 'class')
    #sns.kdeplot(data=data, x='Tmag', hue='class')
    sns.displot(data = data, x='Tmag', hue='class', kind='kde', common_norm=False, palette=custom_palette)
    #plt.title('Log periods colored by class')
    plt.title('Stellar Density kde plot by class')
    plt.xlabel('TESS Magnitude')
    plt.ylabel('Density')
    plt.xticks(rotation=45)
    plt.gca().invert_xaxis()
    plt.tight_layout()
    plt.savefig("Tmag_kde_plotnew2.png", dpi=300)
    plt.show()
def radius_period_plot():
    data = fetch_pathdataframe_in_batches()
    custom_palette = {
        'Delta Scuti': '#1f77b4',
        'RR Lyrae': '#ff7f0e',
        'Eclipsing Binaries': '#2ca02c',
        'Rotation Modulation': '#d62728'
    }
    # data = data[data['Teff'] <= 20000]
    # data = data[(data['Tmag'] >= 5) & (data['Tmag'] <= 14)]
    # data['log Teff'] = np.log10(data['Teff'])
    # data['log Tmag'] = np.log10(data['Tmag'])
    data['log period'] = np.log10(data['period'])
    #data = data[data['rad'] <= 10]
    sns.set(style="whitegrid")
    plt.figure(figsize=(12, 6))
    #sns.scatterplot(data=data, x='log period', hue = 'class')
    sns.scatterplot(data=data, x='log period', y='GAIAmag', hue='class', palette=custom_palette)
    #plt.title('Log periods colored by class')
    plt.title('GAIA G Magnitude vs log Period')
    plt.xlabel('log period')
    plt.ylabel('GAIA G Magnitude')
    plt.xticks(rotation=45)
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig("Gmag_vs_log_period3.png", dpi=300)
    plt.show()

def temp_count_image():
    data = fetch_pathdataframe_in_batches()
    custom_palette = {
        'Delta Scuti': '#1f77b4',
        'RR Lyrae': '#ff7f0e',
        'Eclipsing Binaries': '#2ca02c',
        'Rotation Modulation': '#d62728'
    }
    data['log period'] = np.log10(data['period'])
    # data = data[data['Teff'] <= 12500]
    sns.set_theme(style="whitegrid", font_scale=1.5)
    plt.figure(figsize=(12, 6))
    sns.histplot(data=data, x='log period', hue = 'class',  bins=100, kde=True, palette=custom_palette, stat='density', common_norm=False)
    #sns.kdeplot(data=data, x='Teff', hue='class',
    plt.title('Normalized Count of Objects by log Period')
    plt.xlabel('log Period')
    plt.ylabel('Normalized count of Objects')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("logPeriod.png", dpi=300)

if __name__ == '__main__':
    temp_count_image()
