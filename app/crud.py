"""All database operations. Every query uses ? placeholders (no SQL injection)."""
from datetime import datetime
from typing import Optional

from .database import get_connection

ID_START = 1000  # first ticket gets id 1 -> TCK-1001


def _row_to_dict(row) -> dict:
    d = dict(row)
    d.pop("id", None)
    return d


def create_ticket(data: dict) -> dict:
    created_at = datetime.now().replace(microsecond=0).isoformat()
    with get_connection() as conn:
        cur = conn.execute(
            """INSERT INTO tickets
               (customer_name, email, subject, description, priority, status, created_at)
               VALUES (?, ?, ?, ?, ?, 'Open', ?)""",
            (data["customer_name"], data["email"], data["subject"],
             data["description"], data["priority"], created_at),
        )
        ticket_id = f"TCK-{ID_START + cur.lastrowid}"
        conn.execute("UPDATE tickets SET ticket_id = ? WHERE id = ?",
                     (ticket_id, cur.lastrowid))
        row = conn.execute("SELECT * FROM tickets WHERE id = ?",
                           (cur.lastrowid,)).fetchone()
    return _row_to_dict(row)


def get_ticket(ticket_id: str) -> Optional[dict]:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM tickets WHERE ticket_id = ?",
                           (ticket_id.upper(),)).fetchone()
    return _row_to_dict(row) if row else None


def list_tickets(status=None, priority=None, email=None, ticket_id=None) -> list:
    query = "SELECT * FROM tickets WHERE 1=1"
    params = []
    if status:
        query += " AND status = ?"
        params.append(status)
    if priority:
        query += " AND priority = ?"
        params.append(priority)
    if email:
        query += " AND LOWER(email) = LOWER(?)"
        params.append(email)
    if ticket_id:
        query += " AND ticket_id = ?"
        params.append(ticket_id.upper())
    query += " ORDER BY id"
    with get_connection() as conn:
        rows = conn.execute(query, params).fetchall()
    return [_row_to_dict(r) for r in rows]


def update_ticket(ticket_id: str, status=None, priority=None) -> Optional[dict]:
    sets, params = [], []
    if status:
        sets.append("status = ?")
        params.append(status)
    if priority:
        sets.append("priority = ?")
        params.append(priority)
    params.append(ticket_id.upper())
    with get_connection() as conn:
        cur = conn.execute(f"UPDATE tickets SET {', '.join(sets)} WHERE ticket_id = ?",
                           params)
        if cur.rowcount == 0:
            return None
        row = conn.execute("SELECT * FROM tickets WHERE ticket_id = ?",
                           (ticket_id.upper(),)).fetchone()
    return _row_to_dict(row)


def summary() -> dict:
    with get_connection() as conn:
        row = conn.execute(
            """SELECT
                 COUNT(*) AS total,
                 COALESCE(SUM(status = 'Open'), 0)        AS open_c,
                 COALESCE(SUM(status = 'In Progress'), 0) AS prog_c,
                 COALESCE(SUM(status = 'Resolved'), 0)    AS res_c,
                 COALESCE(SUM(priority = 'High'), 0)      AS high_c
               FROM tickets"""
        ).fetchone()
    return {"total_tickets": row["total"], "open": row["open_c"],
            "in_progress": row["prog_c"], "resolved": row["res_c"],
            "high_priority": row["high_c"]}
