import unittest
from pathlib import Path
from unittest.mock import patch
import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]

class PagesTest(unittest.TestCase):
    def test_all_pages(self):
        def json_fixture(url, *args, **kwargs):
            return pd.DataFrame({"lon": [-122.4], "lat": [37.76], "lon2": [-122.3], "lat2": [37.8],
                                 "exits": [100], "name": ["Fixture"], "outbound": [10]})

        def csv_fixture(url, *args, **kwargs):
            return pd.DataFrame({"Region": ["China", "United States of America"], "2020": [1000000, 2000000]})

        for page in [ROOT / "Hello.py", *sorted((ROOT / "pages").glob("*.py"))]:
            with self.subTest(page=page.name), patch("pandas.read_json", side_effect=json_fixture), patch("pandas.read_csv", side_effect=csv_fixture):
                app = AppTest.from_file(str(page), default_timeout=180).run()
                self.assertEqual(len(app.exception), 0, str(app.exception))
                self.assertEqual(len(app.error), 0, str(app.error))

if __name__ == "__main__":
    unittest.main()
