from typing import Optional, Tuple, Dict, Any, List
from django.db import connections

def fetchone(sql: str, params: Tuple = ()) -> Optional[Dict[str, Any]]:
    with connections['doclines_roaming_tracing'].cursor() as cur:
        cur.execute(sql, params)
        row = cur.fetchone()
        if not row:
            return None
        cols = [c[0] for c in cur.description]
        return dict(zip(cols, row))

def execute(sql: str, params: Tuple = ()) -> int:
    with connections['doclines_roaming_tracing'].cursor() as cur:
        cur.execute(sql, params)
        return cur.rowcount