"""Idempotent seed of NON-SENSITIVE reference data: permissions, roles and
role-permission mappings. Safe to run any number of times.

It deliberately creates NO administrator, NO password, and no Guru profile,
story, article, course or donation content.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Permission, Role

PERMISSIONS: dict[str, dict[str, str]] = {
    "profile": {"read": "View Guru profile", "update": "Update Guru profile"},
    "stories": {
        "create": "Create stories", "read": "View stories", "update": "Edit stories",
        "delete": "Delete stories", "publish": "Publish stories",
    },
    "articles": {
        "create": "Create articles", "read": "View articles", "update": "Edit articles",
        "delete": "Delete articles", "publish": "Publish articles",
    },
    "gallery": {
        "create": "Upload media and create albums", "read": "View gallery and media",
        "update": "Edit gallery and media", "delete": "Delete gallery items and media",
    },
    "courses": {
        "create": "Create courses", "read": "View courses", "update": "Edit courses",
        "delete": "Delete courses",
    },
    "batches": {
        "create": "Create batches", "read": "View batches", "update": "Edit batches",
        "delete": "Delete batches",
    },
    "registrations": {"read": "View course registrations", "update": "Manage registrations"},
    "payments": {"read": "View payments"},
    "donation_schemes": {
        "create": "Create donation schemes", "read": "View donation schemes",
        "update": "Edit donation schemes", "delete": "Delete donation schemes",
    },
    "donations": {"read": "View donations"},
    "admins": {"manage": "Manage administrator accounts"},
    "roles": {"manage": "Manage roles and permissions"},
    "activity_logs": {"read": "View admin activity logs"},
    "dashboard": {"read": "View dashboard statistics"},
}


def _all(*modules: str) -> set[str]:
    return {f"{m}.{a}" for m in modules for a in PERMISSIONS[m]}


ALL_PERMISSIONS = _all(*PERMISSIONS)

ROLES: dict[str, tuple[str, set[str]]] = {
    "Super Admin": ("Full access to every module", ALL_PERMISSIONS),
    "Content Admin": (
        "Manages the Guru profile, stories, articles and gallery",
        _all("profile", "stories", "articles", "gallery") | {"dashboard.read"},
    ),
    "Course Admin": (
        "Manages courses, batches and registrations",
        _all("courses", "batches") | {"registrations.read", "registrations.update", "dashboard.read"},
    ),
    "Finance Admin": (
        "Views payments and donations; manages donation schemes",
        _all("donation_schemes")
        | {"payments.read", "donations.read", "registrations.read", "dashboard.read"},
    ),
}


def seed_reference_data(session: Session) -> dict[str, int]:
    """Create whatever is missing; never duplicates or removes anything.
    The caller commits."""
    created = {"permissions": 0, "roles": 0, "role_permissions": 0}

    perms = {p.name: p for p in session.scalars(select(Permission))}
    for module, actions in PERMISSIONS.items():
        for action, description in actions.items():
            name = f"{module}.{action}"
            if name not in perms:
                perms[name] = Permission(
                    name=name, module=module, action=action, description=description
                )
                session.add(perms[name])
                created["permissions"] += 1

    roles = {r.name: r for r in session.scalars(select(Role))}
    for role_name, (description, wanted) in ROLES.items():
        role = roles.get(role_name)
        if role is None:
            role = Role(name=role_name, description=description)
            session.add(role)
            roles[role_name] = role
            created["roles"] += 1
        session.flush()
        have = {p.name for p in role.permissions}
        for perm_name in sorted(wanted - have):
            role.permissions.append(perms[perm_name])
            created["role_permissions"] += 1

    session.flush()
    return created
