from typing import Optional

import pandas as pd
from astroquery.gaia import Gaia
from astroquery.mast import Catalogs


def get_gaia_source_row_for_gaia_source_id(gaia_source_id: int) -> pd.Series:
    gaia_job = Gaia.launch_job(f'select * from gaiadr3.gaia_source where source_id={gaia_source_id}')
    query_results_data_frame = gaia_job.get_results().to_pandas()
    gaia_row = query_results_data_frame.iloc[0]
    return gaia_row


def get_tess_input_catalog_row_for_tic_id(tic_id: int) -> pd.Series:
    tic_row = Catalogs.query_criteria(catalog='TIC', ID=tic_id).to_pandas()
    return tic_row.iloc[0]


def get_gaia_source_id_for_tic_id(tic_id: int) -> Optional[int]:
    tic_row = get_tess_input_catalog_row_for_tic_id(tic_id)
    gaia_source_id_string = tic_row['GAIA']
    if pd.notna(gaia_source_id_string):
        gaia_source_id = int(gaia_source_id_string)
        return gaia_source_id
    else:
        return None


def get_tic_ids_for_gaia_source_ids(gaia_source_ids: list[int]) -> list[int]:
    tic_row_for_gaia_source_id_astropy_table = Catalogs.query_criteria(catalog="TIC", GAIA=gaia_source_ids)
    tic_row_for_gaia_source_id_data_frame = tic_row_for_gaia_source_id_astropy_table.to_pandas()
    tic_id_strings = tic_row_for_gaia_source_id_data_frame['ID'].values
    tic_ids = [int(tic_id_string) for tic_id_string in tic_id_strings]
    return tic_ids


# tic_id = 61259706956316800
# tic_row = get_tess_input_catalog_row_for_tic_id(tic_id)
# gaia_source_id_for_tic_id = get_gaia_source_id_for_tic_id(tic_id)
#other_gaia_source_id = 244893954275107200
#gaia_source_row = get_gaia_source_row_for_gaia_source_id(gaia_source_id_for_tic_id)
#other_tic_id = get_tic_ids_for_gaia_source_ids(other_gaia_source_id)
#print(other_tic_id)