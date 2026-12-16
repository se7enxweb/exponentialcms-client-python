"""The client against tests/mock_server.py: python3 tests/smoke.py (after pip install .)"""
import exponentialcms_client

configuration = exponentialcms_client.Configuration(host="http://127.0.0.1:8765/api/content/v1")
with exponentialcms_client.ApiClient(configuration) as client:
    version = exponentialcms_client.ContractApi(client).get_version()
assert version.api == 1 and version.kernel == "6.0.15stable", version
print(f"PASS get_version: API v{version.api}, kernel {version.kernel}, schema {version.schema_hash}")
