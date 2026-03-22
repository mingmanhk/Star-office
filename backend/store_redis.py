"""Redis-backed storage for Vercel deployment (Upstash Redis).
Falls back to file-based store_utils when Redis env vars are not set.
"""
import json, os

def _get_redis():
    url = os.getenv("UPSTASH_REDIS_REST_URL")
    token = os.getenv("UPSTASH_REDIS_REST_TOKEN")
    if not url or not token:
        return None
    from upstash_redis import Redis
    return Redis(url=url, token=token)

def _rget(key, default):
    r = _get_redis()
    if not r:
        return None  # signal: use file fallback
    val = r.get(key)
    return json.loads(val) if val else default

def _rset(key, value):
    r = _get_redis()
    if not r:
        return False
    r.set(key, json.dumps(value, ensure_ascii=False))
    return True

# Public API — same shape as store_utils functions

def load_agents_state(path, default_agents):
    val = _rget("agents_state", None)
    if val is not None:
        return val
    # file fallback
    import store_utils
    return store_utils.load_agents_state(path, default_agents)

def save_agents_state(path, agents):
    if not _rset("agents_state", agents):
        import store_utils
        store_utils.save_agents_state(path, agents)

def load_join_keys(path):
    val = _rget("join_keys", None)
    if val is not None:
        return val
    import store_utils
    return store_utils.load_join_keys(path)

def save_join_keys(path, data):
    if not _rset("join_keys", data):
        import store_utils
        store_utils.save_join_keys(path, data)

def load_asset_positions(path):
    val = _rget("asset_positions", None)
    if val is not None:
        return val
    import store_utils
    return store_utils.load_asset_positions(path)

def save_asset_positions(path, data):
    if not _rset("asset_positions", data):
        import store_utils
        store_utils.save_asset_positions(path, data)

def load_asset_defaults(path):
    val = _rget("asset_defaults", None)
    if val is not None:
        return val
    import store_utils
    return store_utils.load_asset_defaults(path)

def save_asset_defaults(path, data):
    if not _rset("asset_defaults", data):
        import store_utils
        store_utils.save_asset_defaults(path, data)

def load_runtime_config(path):
    val = _rget("runtime_config", None)
    if val is not None:
        return val
    import store_utils
    return store_utils.load_runtime_config(path)

def save_runtime_config(path, data):
    if not _rset("runtime_config", data):
        import store_utils
        store_utils.save_runtime_config(path, data)
