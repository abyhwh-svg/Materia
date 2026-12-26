import math
import unittest
import numpy as np
from quantum_shuttle import bec_ground_state, atom_interferometer, bell_correlations, shuttle_response

class QuantumResearchTest(unittest.TestCase):
    def test_noninteracting_ground_state(self):
        b=bec_ground_state(0,0)
        self.assertAlmostEqual(b["norm"],1,places=10)
        self.assertAlmostEqual(b["rms_width"],1/math.sqrt(2),places=4)
        self.assertAlmostEqual(b["center"],0,places=5)
    def test_interaction_and_tilt(self):
        b=bec_ground_state(10,2)
        self.assertGreater(b["rms_width"],1/math.sqrt(2))
        self.assertAlmostEqual(b["center"],-2,places=3)
        self.assertTrue(np.all(b["density"]>=0))
    def test_interferometer_scaling(self):
        a=atom_interferometer(1e-6,.1)
        b=atom_interferometer(1e-6,.2)
        self.assertAlmostEqual(b["phase_rad"],4*a["phase_rad"])
        self.assertAlmostEqual(b["ideal_shot_noise_m_s2"],a["ideal_shot_noise_m_s2"]/4)
        self.assertAlmostEqual(atom_interferometer(0)["phase_rad"],0)
    def test_bell_limits(self):
        self.assertAlmostEqual(bell_correlations(1)["chsh_max"],2*math.sqrt(2))
        self.assertAlmostEqual(bell_correlations(0)["chsh_max"],0)
        self.assertAlmostEqual(bell_correlations(1)["correlation"][90],-1)
    def test_control_bounded_deterministic(self):
        for params in [(0,0,.5),(.6,.15,4),(.15,.03,1.5)]:
            x=shuttle_response(*params); y=shuttle_response(*params)
            for k in ("baseline","oscillator"):
                self.assertTrue(np.isfinite(x[k]["angle_rad"]).all())
                self.assertLessEqual(np.max(np.abs(x[k]["command_nm"])),.6+1e-12)
                np.testing.assert_array_equal(x[k]["angle_rad"],y[k]["angle_rad"])
    def test_input_validation(self):
        for fn,args in [(bec_ground_state,(-1,0)),(atom_interferometer,(1,)),(bell_correlations,(2,)),(shuttle_response,(1,))]:
            with self.assertRaises(ValueError): fn(*args)

if __name__=="__main__":
    unittest.main()
