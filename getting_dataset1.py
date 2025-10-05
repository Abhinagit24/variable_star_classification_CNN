from pathlib import Path

from qusi.data import LightCurveObservationCollection
from qusi.data import LightCurveDataset
from qusi.internal.finite_standard_light_curve_dataset import FiniteStandardLightCurveDataset
from qusi.internal.finite_standard_light_curve_observation_dataset import FiniteStandardLightCurveObservationDataset
from ramjet.photometric_database.tess_two_minute_cadence_light_curve import TessMissionLightCurve


def get_delta_train_paths():
    return list(Path('/media/abhina/Astroproject/drgreg_delta/train_delta').glob('*.fits'))


def get_rrl_train_paths():
    return list(Path('/media/abhina/Astroproject/data_rrlyrae/train_rrl').glob('*.fits'))


def get_short_t_train_paths():
    return list(Path('/media/abhina/Astroproject/data_short_t/train_short_t').glob('*.fits'))


def get_rot_m_train_paths():
    return list(Path('/media/abhina/Astroproject/data_rot_m_new/train_rot_m').glob('*.fits'))


def get_eclipsing_train_paths():
    return list(Path('/media/abhina/Astroproject/data_EB_TESS/train_EB_TESS').glob('*.fits'))

def get_cepheids_train_paths():
    return list(Path('/media/abhina/Astroproject/data_cepheids/train_cepheids').glob('*.fits'))

def get_negatives_train_paths():
    return list(Path('/media/abhina/My Passport/Astroproject/data_negatives/train_negative').glob('*.fits'))
#'/media/abhina/My Passport/Astroproject/data_negatives/train_negative'

def get_delta_validation_paths():
    return list(Path('/media/abhina/Astroproject/drgreg_delta/validation_delta').glob('*.fits'))


def get_rrl_validation_paths():
    return list(Path('/media/abhina/Astroproject/data_rrlyrae/validation_rrl').glob('*.fits'))


def get_short_t_validation_paths():
    return list(Path('/media/abhina/Astroproject/data_short_t/validation_short_t').glob('*.fits'))


def get_rot_m_validation_paths():
    return list(Path('/media/abhina/Astroproject/data_rot_m_new/validation_rot_m').glob('*.fits'))


def get_eclipsing_validation_paths():
    return list(Path('/media/abhina/Astroproject/data_EB_TESS/validation_EB_TESS').glob('*.fits'))

def get_cepheids_validation_paths():
    return list(Path('/media/abhina/Astroproject/data_cepheids/validation_cepheids').glob('*.fits'))

def get_negatives_validation_paths():
    return list(Path('/media/abhina/My Passport/Astroproject/data_negatives/validation_negative').glob('*.fits'))


def get_delta_test_paths():
    return list(Path('/media/abhina/Astroproject/drgreg_delta/test_delta').glob('*.fits'))


def get_rrl_test_paths():
    return list(Path('/media/abhina/Astroproject/data_rrlyrae/test_rrl').glob('*.fits'))


def get_short_t_test_paths():
    return list(Path('/media/abhina/Astroproject/data_short_t/test_short_t').glob('*.fits'))


def get_rot_m_test_paths():
    return list(Path('/media/abhina/Astroproject/data_rot_m_new/test_rot_m').glob('*.fits'))


def get_eclipsing_test_paths():
    return list(Path('/media/abhina/Astroproject/data_EB_TESS/test_EB_TESS').glob('*.fits'))


def get_negatives_test_paths():
    return list(Path('/media/abhina/My Passport/Astroproject/data_negatives/test_negative').glob('*.fits'))
#/media/abhina/My Passport/Astroproject/data_negatives/test_negative

def get_cepheids_test_paths():
    return list(Path('/media/abhina/Astroproject/data_cepheids/test_cepheids').glob('*.fits'))

def load_times_and_fluxes_from_path(path):
    light_curve = TessMissionLightCurve.from_path(path)
    return light_curve.times, light_curve.fluxes


def delta_label_function(path):
    return 0

def rrl_label_function(path):
    return 1

def rot_m_label_function(path):
    return 2

def eclipsing_label_function(path):
    return 3

def negatives_label_function(path):
    return 4

def cepheids_label_function(path):
    return 5

def short_t_label_function(path):
    return 6

def get_train_dataset():
    train_light_curve_collection_zero = LightCurveObservationCollection.new(
        get_paths_function=get_delta_train_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=delta_label_function)
    train_light_curve_collection_one = LightCurveObservationCollection.new(
        get_paths_function=get_rrl_train_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=rrl_label_function)
    train_light_curve_collection_two = LightCurveObservationCollection.new(
        get_paths_function=get_rot_m_train_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=rot_m_label_function)
    train_light_curve_collection_three = LightCurveObservationCollection.new(
        get_paths_function=get_eclipsing_train_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=eclipsing_label_function)
    train_light_curve_collection_four = LightCurveObservationCollection.new(
        get_paths_function=get_negatives_train_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=negatives_label_function)
    train_light_curve_dataset = LightCurveDataset.new(
        standard_light_curve_collections=[train_light_curve_collection_zero,
                                          train_light_curve_collection_one,
                                          train_light_curve_collection_two,
                                          train_light_curve_collection_three,
                                          train_light_curve_collection_four])
    return train_light_curve_dataset

'''
train_light_curve_collection_two = LightCurveObservationCollection.new(
        get_paths_function=get_short_t_train_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=short_t_label_function)
'''
def get_validation_dataset():
    validation_light_curve_collection_zero = LightCurveObservationCollection.new(
        get_paths_function=get_delta_validation_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=delta_label_function)
    validation_light_curve_collection_one = LightCurveObservationCollection.new(
        get_paths_function=get_rrl_validation_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=rrl_label_function)
    validation_light_curve_collection_two = LightCurveObservationCollection.new(
        get_paths_function=get_rot_m_validation_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=rot_m_label_function)
    validation_light_curve_collection_three = LightCurveObservationCollection.new(
        get_paths_function=get_eclipsing_validation_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=eclipsing_label_function)
    validation_light_curve_collection_four = LightCurveObservationCollection.new(
        get_paths_function=get_negatives_validation_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=negatives_label_function)
    validation_light_curve_dataset = LightCurveDataset.new(
        standard_light_curve_collections=[validation_light_curve_collection_zero,
                                          validation_light_curve_collection_one,
                                          validation_light_curve_collection_two,
                                          validation_light_curve_collection_three,
                                          validation_light_curve_collection_four])
    return validation_light_curve_dataset
'''
validation_light_curve_collection_two = LightCurveObservationCollection.new(
        get_paths_function=get_short_t_validation_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=short_t_label_function)
'''

def get_test_dataset():
    test_light_curve_collection_zero = LightCurveObservationCollection.new(
        get_paths_function=get_delta_test_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=delta_label_function)
    test_light_curve_collection_one = LightCurveObservationCollection.new(
        get_paths_function=get_rrl_test_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=rrl_label_function)
    test_light_curve_collection_two = LightCurveObservationCollection.new(
        get_paths_function=get_rot_m_test_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=rot_m_label_function)
    test_light_curve_collection_three = LightCurveObservationCollection.new(
        get_paths_function=get_eclipsing_test_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=eclipsing_label_function)
    test_light_curve_collection_four = LightCurveObservationCollection.new(
        get_paths_function=get_negatives_test_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=negatives_label_function)
    test_light_curve_dataset = FiniteStandardLightCurveObservationDataset.new(
        light_curve_collections=[test_light_curve_collection_zero,
                                          test_light_curve_collection_one,
                                          test_light_curve_collection_two,
                                          test_light_curve_collection_three,
                                          test_light_curve_collection_four])
    return test_light_curve_dataset

'''
   test_light_curve_collection_two = LightCurveObservationCollection.new(
        get_paths_function=get_short_t_test_paths,
        load_times_and_fluxes_from_path_function=load_times_and_fluxes_from_path,
        load_label_from_path_function=short_t_label_function)
'''