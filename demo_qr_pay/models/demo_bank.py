# -*- coding: utf-8 -*-
from odoo import _, fields, models
from odoo.exceptions import UserError


class DemoBank(models.Model):
    _name = "demo.bank"
    _description = "Demo bank"
    _order = "is_default desc, name"

    name = fields.Char(required=True)
    account = fields.Char(required=True)
    state = fields.Selection(
        [("active", "Active"), ("closed", "Closed")], default="active", required=True)
    is_default = fields.Boolean(readonly=True, copy=False)

    def action_make_default(self):
        """Only an active bank can be the default; others are cleared."""
        self.ensure_one()
        if self.state != "active":
            raise UserError(_("Only an active bank can be the default."))
        self.search([("is_default", "=", True), ("id", "!=", self.id)]).write(
            {"is_default": False})
        self.write({"is_default": True})
        return True
