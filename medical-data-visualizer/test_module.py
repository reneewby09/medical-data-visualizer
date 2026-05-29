import unittest
import matplotlib as mpl
import medical_data_visualizer


class MedicalDataVisualizerTestCase(unittest.TestCase):
    def test_df_loaded(self):
        self.assertIn('overweight', medical_data_visualizer.df.columns)
        self.assertEqual(medical_data_visualizer.df['overweight'].isin([0, 1]).all(), True)
        self.assertEqual(medical_data_visualizer.df['cholesterol'].isin([0, 1]).all(), True)
        self.assertEqual(medical_data_visualizer.df['gluc'].isin([0, 1]).all(), True)

    def test_draw_cat_plot_returns_figure(self):
        fig = medical_data_visualizer.draw_cat_plot()
        self.assertIsInstance(fig, mpl.figure.Figure)
        self.assertEqual(len(fig.axes), 2)
        titles = [ax.get_title() for ax in fig.axes]
        self.assertIn('cardio = 0', titles)
        self.assertIn('cardio = 1', titles)

    def test_draw_heat_map_returns_figure(self):
        fig = medical_data_visualizer.draw_heat_map()
        self.assertIsInstance(fig, mpl.figure.Figure)
        titles = [ax.get_title() for ax in fig.axes]
        self.assertIn('Correlation Matrix', titles)


if __name__ == '__main__':
    unittest.main()
