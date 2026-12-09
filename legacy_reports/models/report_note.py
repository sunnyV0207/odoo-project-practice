# -*- coding: utf-8 -*-
from odoo import api, fields, models


class LegacyReportNote(models.Model):
    _name = "legacy.report.note"
    _description = "Report note"

    name = fields.Char(required=True)
    short_name = fields.Char(compute="_compute_short_name")

    @api.depends("name")
    def _compute_short_name(self):
        for rec in self:
            rec.short_name = (rec.name or "")[:10]
