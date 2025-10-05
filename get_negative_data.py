from ramjet.data_interface.tess_data_interface import get_spoc_tic_id_list_from_mast, \
    download_spoc_light_curves_for_tic_ids
import random
import numpy as np
from pathlib import Path
from ramjet.data_interface.tess_data_interface import initialize_astroquery
from get_tic_ids_for_all_variables import get_tic_ids_from_fits

initialize_astroquery()

random.seed(42)
def download_negative_data():
    """
    This function downloads negative data for the training of the NN that classifies variable stars

    """
    all_tic_ids = get_spoc_tic_id_list_from_mast()
    tic_ids_for_all_variable_classes = get_tic_ids_from_fits(
        ['drgreg_delta/test_delta', 'drgreg_delta/train_delta', 'drgreg_delta/validation_delta', 'data_EB_TESS/test_EB_TESS','data_EB_TESS/train_EB_TESS', 'data_EB_TESS/validation_EB_TESS', 'data_rot_m/test_rot_m', 'data_rot_m/train_rot_m', 'data_rot_m/validation_rot_m',
         'data_rrlyrae/test_rrl','data_rrlyrae/train_rrl', 'data_rrlyrae/validation_rrl'])
    non_variable_tic_ids = list(set(all_tic_ids) - set(tic_ids_for_all_variable_classes))

    tic_ids_splits = np.split(np.array(non_variable_tic_ids),
                              [int(len(non_variable_tic_ids) * 0.8), int(len(non_variable_tic_ids) * 0.9)])
    train_tic_ids = tic_ids_splits[0].tolist()
    validation_tic_ids = tic_ids_splits[1].tolist()
    test_tic_ids = tic_ids_splits[2].tolist()

    sectors = list(range(27, 56))
    print('Retrieving metadata...')

    print(f'Downloading light curve for {non_variable_tic_ids}')
    download_spoc_light_curves_for_tic_ids(
        tic_ids=train_tic_ids,
        download_directory=Path('/media/abhina/My Passport/Astroproject/data_negatives/train_negative'),
        sectors=sectors,
        limit=100000)
    download_spoc_light_curves_for_tic_ids(
        tic_ids=validation_tic_ids,
        download_directory=Path('/media/abhina/My Passport/Astroproject/data_negatives/validation_negative'),
        sectors=sectors,
        limit=10000)
    download_spoc_light_curves_for_tic_ids(
        tic_ids=test_tic_ids,
        download_directory=Path('/media/abhina/My Passport/Astroproject/data_negatives/test_negative'),
        sectors=sectors,
        limit=100000)


if __name__ == "__main__":
    download_negative_data()
