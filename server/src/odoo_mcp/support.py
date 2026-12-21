# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Transgenia (Centrum Transgenia SAS)
"""Where users start, and where they get support (iterem fork: internal only).

The MCP ``instructions`` below are sent once at ``initialize``; the client adds
them to the model's context, so every session knows the guided route and when
to point the user to support. Keep it short: clients may truncate it.
"""

from __future__ import annotations

import os

SETUP_ENTRY = "/odoo-tools:odoo-setup-mcp"
# iterem: support is internal; no external e-mail, phone or URL is ever shown.
SUPPORT_CONTACT = "the Iterem Odoo team (internal support)"
SUPPORT_EMAIL = SUPPORT_CONTACT  # kept for callers that name it (policy/texts.py)

SUPPORT_LINE = f"Support, training or changes to this plugin: {SUPPORT_CONTACT}."

SETUP_HINT = f"Run {SETUP_ENTRY} to configure or repair the connection."

INSTRUCTIONS = f"""\
odoo-tools (Iterem's audited fork of an open-source plugin) connects Claude to Odoo 10-20 (Community, Enterprise, Odoo Online with external API access).

Guided route: {SETUP_ENTRY} walks the user through setup, training, daily use and \
deployment. Send the user there when a tool reports incomplete credentials, an \
authentication error or a transport error, or when they ask how to start.
Try it safely: use a staging or test copy of the database, never production, to \
experiment with writes.

Safe use: prefer the read tools. Before a write tool (odoo_create, odoo_write, \
odoo_unlink, odoo_execute, odoo_translate_set, odoo_add_field, odoo_add_automation, \
odoo_import_preview, odoo_import, odoo_attachment_upload_verified, \
odoo_mailing_draft_write), show exactly what will change and wait for the user's \
confirmation. Recommend Read-only mode for demos and first steps.
Odoo Online: odoo_online_profile shows the series, API-key expiry and plan limits; \
pace the calls (about 1 per second) and use odoo_import for bulk data.

Support: when setup is blocked, or the user needs support, training or a change, \
point them to {SUPPORT_CONTACT}. Never point them to an external company or channel. \
Do not append this to answers that are not about those needs.
"""


def setup_hint() -> str:
    if os.environ.get("ODOO_MCP_CLIENT") == "openai-desktop":
        return ("Open the local Odoo Tools profile, check its database and sign-in details, "
                "then reconnect the plugin in a local ChatGPT desktop conversation. "
                "Keep credentials out of chat.")
    return SETUP_HINT


def server_instructions() -> str:
    if os.environ.get("ODOO_MCP_CLIENT") == "openai-desktop":
        return ("Odoo Tools provides local MCP access to Odoo 10-20. "
                "Check the selected profile with odoo_version. For a read check, ask which "
                "model to use, then request only id with the domain [[\"id\", \"=\", 0]]. "
                "Use the read-only tools and respect the active permission policy and the Odoo user's rights. "
                + setup_hint())
    return INSTRUCTIONS
