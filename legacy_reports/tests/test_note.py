# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestReportNote(TransactionCase):

    def test_short_name_is_cut(self):
        note = self.env["legacy.report.note"].create({"name": "A very long report name"})
        self.assertEqual(note.short_name, "A very lon")
