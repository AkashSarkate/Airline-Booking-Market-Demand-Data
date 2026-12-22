import unittest
from types import SimpleNamespace

try:
    import app as airline_app
    from data_utils import analyze_data, get_mock_data
    from models import Bookmark, Flight, db
    HAS_DEPS = True
except ModuleNotFoundError:
    HAS_DEPS = False


@unittest.skipUnless(HAS_DEPS, "Flask/pandas/plotly not installed in this environment")
class AirlineDashboardTestCase(unittest.TestCase):
    def setUp(self):
        airline_app.app.config.update(
            TESTING=True,
            SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
        )
        with airline_app.app.app_context():
            db.drop_all()
            db.create_all()
            for item in get_mock_data():
                db.session.add(Flight(**item))
            db.session.commit()
        self.client = airline_app.app.test_client()

    def test_analyze_data_empty_list(self):
        res = analyze_data([])
        self.assertEqual(res["popular_routes"], {})
        self.assertEqual(res["avg_price"], {})
        self.assertEqual(res["route_flight_ids"], {})
        self.assertEqual(res["chart_html"], "")

    def test_analyze_data_case_insensitive_filter_and_ids(self):
        flights = [
            SimpleNamespace(id=10, route="SYD-MEL", price=150, date="2025-07-04"),
            SimpleNamespace(id=11, route="SYD-BNE", price=200, date="2025-07-05"),
        ]
        res = analyze_data(flights, origin="syd", destination="bne")
        self.assertEqual(res["popular_routes"], {"SYD-BNE": 1})
        self.assertEqual(res["route_flight_ids"], {"SYD-BNE": 11})

    def test_dashboard_and_filter(self):
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b"SYD-MEL", resp.data)

        resp_filtered = self.client.get("/?from=bne&to=mel")
        self.assertEqual(resp_filtered.status_code, 200)
        self.assertIn(b"BNE-MEL", resp_filtered.data)
        self.assertNotIn(b"SYD-BNE", resp_filtered.data)

    def test_bookmark_uses_real_flight_id(self):
        with airline_app.app.app_context():
            bne_flight = Flight.query.filter_by(route="BNE-MEL").first()
            bne_id = bne_flight.id

        resp = self.client.get(f"/bookmark/{bne_id}", follow_redirects=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn(b"BNE-MEL", resp.data)
        with airline_app.app.app_context():
            saved = Bookmark.query.all()
            self.assertEqual(len(saved), 1)
            self.assertEqual(saved[0].route, "BNE-MEL")

    def test_bookmark_missing_flight_returns_404(self):
        resp = self.client.get("/bookmark/99999")
        self.assertEqual(resp.status_code, 404)


if __name__ == "__main__":
    unittest.main()
