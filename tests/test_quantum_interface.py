"""Exercise the actual Streamlit components without accounts or secrets."""
import unittest
from streamlit.testing.v1 import AppTest

class QuantumInterfaceTest(unittest.TestCase):
    def check(self, render, key, choices):
        app=AppTest.from_string("from quantum_shuttle_ui import "+render+"\n"+render+"(lambda text:text)",default_timeout=20)
        app.run()
        self.assertEqual(len(app.exception),0)
        for choice in choices:
            app.radio(key=key).set_value(choice).run()
            self.assertEqual(len(app.exception),0)
    def test_studio_research_models(self):
        self.check("render_studio","quantum_studio_model",["Bose–Einstein condensate","Electron–photon entanglement","Shuttle control comparison"])
    def test_materia_research_models(self):
        self.check("render_materia","quantum_materia_model",["Bose–Einstein condensate","Electron–photon entanglement"])

if __name__=="__main__":
    unittest.main()
