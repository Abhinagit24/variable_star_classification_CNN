import torch
import pandas as pd
from qusi.experimental.metric import CrossEntropyAlt, MulticlassAccuracyAlt, MulticlassAUROCAlt
from qusi.session import finite_datasets_test_session, get_device
from Hadryss_new2 import HadryssMultiClassScoreEndModuleNew, HadryssNew
from getting_dataset1 import get_test_dataset

def main():
    test_light_curve_dataset = get_test_dataset()
    model = HadryssNew.new(end_module=HadryssMultiClassScoreEndModuleNew(number_of_classes=5))
    model.load_state_dict(torch.load('/home/abhina/Astroproject/sessions/wild-microwave-108_latest_model.pt'))
    metric_functions = [CrossEntropyAlt(), MulticlassAccuracyAlt(number_of_classes=5),
                        MulticlassAUROCAlt(number_of_classes=5)]
    results = finite_datasets_test_session(test_datasets=[test_light_curve_dataset], model=model,
                                           metric_functions=metric_functions, batch_size=500)
    results_df = pd.DataFrame(results)
    results_df.to_csv("test_results108.csv", index=False)


if __name__ == '__main__':
    main()
