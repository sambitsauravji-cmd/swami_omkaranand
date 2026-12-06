"""Generate docs/DATABASE_SCHEMA_REFERENCE.md straight from the models, so the
column/constraint/index reference can never drift from the code.

Run from backend/:  python scripts/generate_schema_reference.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import CheckConstraint, ForeignKeyConstraint, UniqueConstraint  # noqa: E402
from sqlalchemy.dialects import postgresql  # noqa: E402

import app.models  # noqa: E402,F401
from app.database.base import Base  # noqa: E402

out = ["# Database Schema Reference (auto-generated)", "",
       "Generated from the SQLAlchemy models by `backend/scripts/generate_schema_reference.py`.",
       "Do not edit by hand; re-run the script after model changes.", ""]

for table in sorted(Base.metadata.tables.values(), key=lambda t: t.name):
    out += [f"## `{table.name}`", "", "| Column | Type | Null | Default |", "|---|---|---|---|"]
    for c in table.columns:
        default = ""
        if c.server_default is not None:
            default = str(getattr(c.server_default.arg, "text", c.server_default.arg))
        pk = " (PK)" if c.primary_key else ""
        out.append(f"| {c.name}{pk} | {c.type.compile(dialect=postgresql.dialect())} | "
                   f"{'yes' if c.nullable else 'no'} | {default} |")
    out.append("")
    for con in sorted(table.constraints, key=lambda x: str(x.name)):
        if isinstance(con, ForeignKeyConstraint):
            for fk in con.elements:
                out.append(f"- **FK** `{con.name}`: {fk.parent.name} → {fk.target_fullname} "
                           f"(ON DELETE {con.ondelete or 'NO ACTION'})")
        elif isinstance(con, UniqueConstraint):
            out.append(f"- **UNIQUE** `{con.name}`: ({', '.join(c.name for c in con.columns)})")
        elif isinstance(con, CheckConstraint):
            out.append(f"- **CHECK** `{con.name}`: `{con.sqltext}`")
    for ix in sorted(table.indexes, key=lambda x: str(x.name)):
        where = ix.dialect_options["postgresql"].get("where")
        out.append(f"- **INDEX{' UNIQUE' if ix.unique else ''}** `{ix.name}`: "
                   f"({', '.join(c.name for c in ix.columns)})" + (f" WHERE `{where}`" if where is not None else ""))
    out.append("")

dest = Path(__file__).resolve().parents[2] / "docs" / "DATABASE_SCHEMA_REFERENCE.md"
dest.parent.mkdir(exist_ok=True)
dest.write_text("\n".join(out), encoding="utf-8")
print("Wrote", dest)
