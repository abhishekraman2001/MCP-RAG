import os

def test_flight(config):
    if os.getenv("FLIGHT_API_KEY"):
        return True, "Flight API key exists"
    return False, "Missing FLIGHT_API_KEY"