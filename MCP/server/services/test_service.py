import json
from datetime import datetime

from server.services.source_service import get_source, update_status
from server.connectors.web_connector import test_web
from server.connectors.flight_connector import test_flight
from server.connectors.oracle_connector import test_oracle


def test_source(source_id):
    source = get_source(source_id)

    if not source:
        return {"error": "Source not found"}

    config = json.loads(source["config_json"])
    source_type = source["type"]

    if source_type == "web_search":
        ok, msg = test_web(config)
    elif source_type == "flight_api":
        ok, msg = test_flight(config)
    elif source_type == "oracle":
        ok, msg = test_oracle(config)
    else:
        ok, msg = False, "Unsupported type"

    status = "passed" if ok else "failed"
    tested_at = datetime.utcnow().isoformat()

    update_status(source_id, status, tested_at)

    return {
        "id": source_id,
        "name": source["name"],
        "status": status,
        "message": msg
    }