def test_oracle(config):
    # For demo (no real Oracle required)
    if config.get("host") == "localhost":
        return True, "Oracle config looks valid (demo)"
    return False, "Invalid Oracle config"