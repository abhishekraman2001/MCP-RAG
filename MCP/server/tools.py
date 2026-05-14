# tools.py
from db import list_sources, add_source, get_source_by_name

def tool_list_sources():
    return list_sources()

def tool_add_source_config(name, source_type, config):
    return add_source(name, source_type, config)

def tool_test_source(name):
    source = get_source_by_name(name)
    if not source:
        return {"status": "error", "message": "Source not found"}

    if source["type"] == "web_search":
        return {"status": "success", "message": f"Web search source '{name}' looks configured"}

    if source["type"] == "flight_search":
        return {"status": "success", "message": f"Flight source '{name}' looks configured"}

    if source["type"] == "oracle":
        cfg = source["config"]
        required = ["host", "port", "service_name", "username"]
        missing = [k for k in required if k not in cfg]
        if missing:
            return {"status": "error", "message": f"Missing fields: {missing}"}
        return {"status": "success", "message": f"Oracle source '{name}' config looks valid"}

    return {"status": "error", "message": f"Unknown source type: {source['type']}"}