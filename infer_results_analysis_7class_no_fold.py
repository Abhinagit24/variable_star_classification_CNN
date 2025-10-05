import pandas as pd
from astroquery.mast import Catalogs
from bokeh.plotting import figure as Figure
from bokeh.layouts import gridplot
from bokeh.io import show, save
from pathlib import Path
import lightkurve as lk
from lightkurve.periodogram import LombScarglePeriodogram
from ramjet.photometric_database.tess_ffi_light_curve import TessFfiLightCurve
import numpy as np


def get_tess_input_catalog_rows_for_tic_ids(tic_ids: list[int]) -> pd.DataFrame:
    tic_data_frame = Catalogs.query_criteria(catalog='TIC', ID=tic_ids).to_pandas()
    return tic_data_frame

def find_period_lk(path_list: list[str]) -> pd.DataFrame:
    results = []
    for path in path_list:
        # try:
        file_to_read = Path(path)
        lc = lk.read(Path(path))
        pg = LombScarglePeriodogram.from_lightcurve(
            lc, minimum_period=0.0138, maximum_period=10
        )
        period = pg.period_at_max_power.value
        results.append({'filename': path, 'period': period})
    return pd.DataFrame(results)


# except FileNotFoundError:
#     print(f" Warning: File not found at '{path}'. Skipping.")
#     results.append({'filename': path, 'period': np.nan})
'''
This function finds TIC IDs from the path 
'''
def find_TICIDs(path):
    id, sector = TessFfiLightCurve().get_tic_id_and_sector_from_file_path(path)
    return id
def fetch_pathdataframe_in_batches(batch_size=1000):
    dataframe = pd.DataFrame()
    data = pd.read_csv('final_catalog108positives.csv')#
    # data['TIC ID'] = data['path'].apply(find_TICIDs)
    data['path'] = data['path'].astype(str)
    data = data.sample(frac=1).reset_index(drop=True)
    paths = data['path'].tolist()
    classes = data['class'].tolist()
    tic_ids = data['TIC ID'].tolist()
    confidences = data['confidence'].tolist()
    sectors = data['Sector'].tolist()
    for i in range(0, len(paths), batch_size):
        batch_paths = paths[i:i+batch_size]
        batch_tic_ids = tic_ids[i:i+batch_size]
        batch_classes = classes[i:i+batch_size]
        batch_confidences = confidences[i:i+batch_size]
        batch_tic_dataframe = get_tess_input_catalog_rows_for_tic_ids(batch_tic_ids)
        batch_period_dataframe = find_period_lk(batch_paths)
        batch_period_dataframe['class'] = batch_classes
        batch_period_dataframe['TIC ID'] = batch_tic_ids
        batch_period_dataframe['confidence'] = batch_confidences
        batch_period_dataframe['Sector'] = sectors[i:i+batch_size]
        # batch_period_dataframe['Sector'] = batch_period_dataframe['path'].apply(find_sectors)
        batch_tic_dataframe['ID'] = batch_tic_dataframe['ID'].astype(int)
        batch_dataframe = batch_tic_dataframe.merge(batch_period_dataframe, left_on='ID', right_on = 'TIC ID', how='right')
        dataframe = pd.concat([dataframe, batch_dataframe], ignore_index=True)
    return dataframe

'''
This function finds sectors from the path 
'''
def find_sectors(path):
    id, sector = TessFfiLightCurve().get_tic_id_and_sector_from_file_path(path)
    return sector


def main():
    '''
    This function creates the final catalog from the inference result saved for a particlar run.
    '''

    def final_catalog(file='test_infer_result.csv'):
        infer_data = pd.read_csv(file)
        split_data = infer_data['confidence'].str.strip('[]').str.split(expand=True)
        split_data.columns = ['Delta Scuti', 'RR Lyrae', 'Rotation Modulation', 'Eclipsing Binaries', 'Negative']
        infer_data = pd.concat([infer_data, split_data], axis=1)
        infer_data = infer_data.drop('confidence', axis=1)
        split_data = split_data.astype(float)
        infer_data['confidence'] = split_data.max(axis=1)
        infer_data['class'] = split_data.idxmax(axis=1)
        infer_data = infer_data.drop(columns=['Delta Scuti', 'RR Lyrae', 'Rotation Modulation', 'Eclipsing Binaries', 'Negative'])
        infer_data = infer_data[infer_data['confidence'] >= 0.95]
        infer_data = infer_data[infer_data['class'] != 'Negative']
        infer_data['Sector'] = infer_data['path'].apply(find_sectors)
        infer_data['TIC ID'] = infer_data['path'].apply(find_TICIDs)
        infer_data.sort_values(by='confidence', ascending=False, inplace=True)
        # infer_data.to_csv("test_final_catalog2.csv", index=False)
        class_TICIDs = infer_data[['TIC ID', 'class']].drop_duplicates(subset='TIC ID')
        class_TICIDs = class_TICIDs.sort_values(by='class')
        #class_TICIDs.to_csv('test_final_catalog1.csv', index=False)
        return infer_data

    def final_catalog_with_periods():
        catalog_df = fetch_pathdataframe_in_batches()

        final_catalog = catalog_df[[
            'ID', 'class', 'confidence', 'period', 'Teff', 'lum', 'Sector', 'GAIAmag','Tmag'
        ]]
        final_catalog.to_csv('final_catalog_periods.csv', index=False)
        return final_catalog
    '''
    This function counts the count of all unique TIC IDs in each class
    '''
    def count_unique_tic_ids_by_class(df, output_file='tic_id_class_counts.csv'):
        class_counts = df.groupby('class')['TIC ID'].nunique().reset_index()
        class_counts.columns = ['class', 'Number of objects found']
        class_counts.to_csv(output_file, index=False)

    '''This function converts the final catalog csv file to a dictionary that contains different dataframes fir each class.
       This dictionary is used later by a function to visualize the infer results'''

    def infer_results_classdf(file='infer_result_108_whole.csv'):
        """
        :param file: a csv file of inferred results of NN
        :return: a dictionary of dataframes for each class and their probabilities, given the probabilities are greater than 0.95.
        """
        column_dataframes = {}
        infer_data = pd.read_csv(file)
        split_data = infer_data['confidence'].str.strip('[]').str.split(expand=True)
        split_data.columns = ['delta', 'rrl', 'rotmod', 'eb', 'neg']
        infer_data = pd.concat([infer_data, split_data], axis=1)
        infer_data = infer_data.drop('confidence', axis=1)
        split_data = split_data.astype(float)
        infer_data['confidence'] = split_data.max(axis=1)
        class_list = list(infer_data.columns[1:6])
        for column in class_list:
            infer_data[column] = infer_data[column].astype(float)
            filtered_df = infer_data[infer_data[column] >= 0.95][['path', 'confidence']]
            filtered_df['class'] = column
            #filtered_df['period'] = filtered_df['path'].apply(find_period_lk)
            column_name = f"{column}"
            column_dataframes[column_name] = filtered_df
        return column_dataframes

    '''This function visualizes the first 100 lights curves from infer results using the dicitonary output from the function above'''

    def visualize_infer_results(column_dataframes):
        """
        :param column_dataframes: The returned result of the infer_results_classdf() function which is a dictionary of dataframes of each classes
        :return: the grid of images of the star candidates of each class predicted by the model
        """
        #class_list = ['rm_p']
        #delta = {key: column_dataframes[key] for key in class_list}
        #rrl = {key: column_dataframes[key] for key in class_list}
        #eb = {key: column_dataframes[key] for key in class_list}
        #rm = {key: column_dataframes[key] for key in class_list}
        #column_dataframes = rm
        figures = []
        for star_class, class_df in column_dataframes.items():
            #class_df = class_df.sort_values(by=class_df.columns[1], ascending=False)
            class_df['path'] = class_df['path'].astype(str)
            paths = class_df['path'].tolist()
            for path in paths[:150]:
                def plot_folded_light_curve(path):
                    light_curve = lk.read(Path(path))
                    #light_curve = light_curve.remove_outliers(sigma=5)
                    light_curve_figure = Figure(x_axis_label='Time', y_axis_label='Flux',
                                                title=str(star_class + '_' + path[-40:]))
                    light_curve_figure.scatter(x=light_curve.time.value, y=light_curve.flux.value)
                    light_curve_figure.line(x=light_curve.time.value, y=light_curve.flux.value,
                                            line_alpha=0.3)
                    return light_curve_figure

                figures.append(plot_folded_light_curve(path))

        grid = gridplot(figures, ncols=5, width=350, height=250)
        return grid

    final_catalog_with_periods()
    # count_unique_tic_ids_by_class(final_catalog())
    # grid = visualize_infer_results(infer_results_classdf())
    # save(grid)
if __name__ == '__main__':
    main()
