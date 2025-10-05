from get_tic_ids_for_all_variables import get_tic_ids_from_fits
import os
from pathlib import Path

# IDlist = [102841799, 86232609, 445882146, 14617089, 395329156, 89522181, 450060164, 27915909, 256096776,
#           382028425, 188081928, 353927180, 350522254, 384014610, 206912019, 244252435, 28236183, 135050395,
#           283308831, 29684896, 356056098, 399577123, 426016676, 277712294, 239668394, 398850090, 389746092,
#           120826158, 356974639, 270615728, 237289012, 11480757, 13722489, 236046394, 311035838, 395059518,
#           3370177, 137136194, 134530498, 361698116, 388940613, 434097226, 72534221, 73764693, 322901721,
#           168628953, 395429348, 219308281, 470196711, 273043307, 237395310, 236980080, 136317809, 256352113,
#           90036720, 258351350, 212356598, 170937974, 186130553, 165725822, 267859075, 167201539, 16740101,
#           402065927, 141801991, 150284425, 410299018, 142258314, 385676428, 359987981, 125501325, 49671442,
#           49899799, 318235547, 410217500, 452376094, 360131999, 50273697, 259543079, 268299560, 201311145,
#           125497512, 352110251, 184176428, 116853937, 293515443, 142587827, 310131379, 158721972, 159105847,
#           159047480, 284855226, 427348923, 49701947, 167208380, 158988347, 452172479, 167722431, 66796225,
#           259901124, 192201543, 125115082, 150251466, 435936714, 32830028, 394230860, 377192658, 251090258,
#           167526485, 452528086, 49799894, 469460566, 401869914, 92234970, 410276444, 293081694, 209313886,
#           24704862, 260003809, 268155874, 284613090, 292825316, 393819751, 452766955, 310308203, 259470701,
#           293109489, 318210930, 66468855, 142120828, 24586751, 266769522, 250386181]

def check_for_overlap():
    """
    This function compares the tic ids of all short timescale variables with non-short timescale variables and print
    the results.
    """
    """'data_short_t/test_short_t', 'data_short_t/train_short_t', 'data_short_t/validation_short_t'"""
    tic_ids_for_delta = get_tic_ids_from_fits(['Astroproject/data_rot_m/train_rot_m'])
    tic_ids_for_non_delta = get_tic_ids_from_fits(
        ['My Passport/Astroproject/data_negatives/train_negative'])
    overlapping_tic_ids = list(set(tic_ids_for_delta) & set(tic_ids_for_non_delta))
    print(len(overlapping_tic_ids))
    print(overlapping_tic_ids)
    return overlapping_tic_ids


def overlapping_data_by_class():
    """
    This function finds the files that are overlapping between the short_t and each non_short_t variable class.
    """
    tic_ids_new = get_tic_ids_from_fits(['Astroproject/data_rot_m/train_rot_m'])
    class_list = ['My Passport/Astroproject/data_negatives/train_negative','My Passport/Astroproject/data_negatives/test_negative','My Passport/Astroproject/data_negatives/validation_negative']
    overlap_files = {}
    for x in class_list:
        class_name = f"{x}"
        overlap_files[class_name] = list(set(tic_ids_new) & set(get_tic_ids_from_fits([x])))
    print(overlap_files)
    return overlap_files
def remove_overlap_from_negatives():
    classlist = ['Astroproject/data_rot_m/test_rot_m', 'Astroproject/data_rot_m/train_rot_m',
                  'Astroproject/data_rot_m/validation_rot_m',
                  'Astroproject/data_rrlyrae/test_rrl', 'Astroproject/data_rrlyrae/train_rrl',
                  'Astroproject/data_rrlyrae/validation_rrl',
                  'My Passport/Astroproject/data_negatives/train_negative',
                  'My Passport/Astroproject/data_negatives/test_negative',
                  'My Passport/Astroproject/data_negatives/validation_negative']
    IDlist = [102841799, 86232609, 445882146, 14617089, 395329156, 89522181, 450060164, 27915909, 256096776,
          382028425, 188081928, 353927180, 350522254, 384014610, 206912019, 244252435, 28236183, 135050395,
          283308831, 29684896, 356056098, 399577123, 426016676, 277712294, 239668394, 398850090, 389746092,
          120826158, 356974639, 270615728, 237289012, 11480757, 13722489, 236046394, 311035838, 395059518,
          3370177, 137136194, 134530498, 361698116, 388940613, 434097226, 72534221, 73764693, 322901721,
          168628953, 395429348, 219308281, 470196711, 273043307, 237395310, 236980080, 136317809, 256352113,
          90036720, 258351350, 212356598, 170937974, 186130553, 165725822, 267859075, 167201539, 16740101,
          402065927, 141801991, 150284425, 410299018, 142258314, 385676428, 359987981, 125501325, 49671442,
          49899799, 318235547, 410217500, 452376094, 360131999, 50273697, 259543079, 268299560, 201311145,
          125497512, 352110251, 184176428, 116853937, 293515443, 142587827, 310131379, 158721972, 159105847,
          159047480, 284855226, 427348923, 49701947, 167208380, 158988347, 452172479, 167722431, 66796225,
          259901124, 192201543, 125115082, 150251466, 435936714, 32830028, 394230860, 377192658, 251090258,
          167526485, 452528086, 49799894, 469460566, 401869914, 92234970, 410276444, 293081694, 209313886,
          24704862, 260003809, 268155874, 284613090, 292825316, 393819751, 452766955, 310308203, 259470701,
          293109489, 318210930, 66468855, 142120828, 24586751, 266769522, 250386181]
    for x in classlist:
        full_path = Path('/media/abhina/' + x)
        for filename in os.listdir(full_path):
            if any(str(id) in filename for id in IDlist):
                file_path = os.path.join(full_path, filename)
                try:
                    os.remove(file_path)
                    print(f"Deleted: {file_path}")
                except Exception as e:
                    print(f"Failed to delete {file_path}. Reason: {e}")


if __name__ == "__main__":
    check_for_overlap()
