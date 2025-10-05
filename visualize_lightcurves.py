import random
from pathlib import Path
from bokeh.layouts import gridplot
from bokeh.io import show,save
from bokeh.plotting import figure as Figure

from ramjet.photometric_database.tess_two_minute_cadence_light_curve import TessMissionLightCurve

def get_light_curve_paths(star_type_path):
    return list(Path(star_type_path).glob('*.fits'))

# 'ts': '/media/abhina/My Passport/Astroproject/gao_cepheids/test_cepheid',
# 'va': '/media/abhina/My Passport/Astroproject/gao_cepheids/validation_cepheid'
def main():
    star_types = {
        'og': '/media/abhina/My Passport/Astroproject/ogle_cepheids/train_cepheid'
    }

    figures = []
    for star_type, path in star_types.items():
        light_curve_paths = get_light_curve_paths(path)
        light_curve_paths.sort()
        #random.shuffle(light_curve_paths)
        for light_curve_path in light_curve_paths:
            def plot_light_curve(light_curve_path):
                light_curve = TessMissionLightCurve.from_path(light_curve_path)
                light_curve_figure = Figure(x_axis_label='Time', y_axis_label='Flux', title=str(light_curve_path.name[30:41])+light_curve_path.name[42:47])
                light_curve_figure.scatter(x=light_curve.times, y=light_curve.fluxes, line_alpha=0.7)
                light_curve_figure.line(x=light_curve.times, y=light_curve.fluxes, line_alpha=0.15)
                return light_curve_figure
            figures.append(plot_light_curve(light_curve_path))
        print(light_curve_paths)
    grid = gridplot(figures, ncols=5, width=250, height=250)
    save(grid)
if __name__ == '__main__':
    main()

