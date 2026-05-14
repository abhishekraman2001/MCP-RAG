import os

def test_web(config):
    if os.getenv("WEB_SEARCH_API_KEY"):
        return True, "Web API key exists"
    return False, "Missing WEB_SEARCH_API_KEY"