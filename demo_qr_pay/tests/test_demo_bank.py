# -*- coding: utf-8 -*-
from odoo.exceptions import UserError
from odoo.tests.common import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestDemoBank(TransactionCase):

    def setUp(self):
        super().setUp()
        self.a = self.env["demo.bank"].create({"name": "A", "account": "111"})
        self.b = self.env["demo.bank"].create({"name": "B", "account": "222"})

    def test_make_default_keeps_only_one(self):
        self.a.action_make_default()
        self.b.action_make_default()
        #self.assertTrue(self.b.is_default)
        self.assertTrue(self.a.is_default)
        self.assertFalse(self.a.is_default)

    def test_closed_bank_cannot_be_default(self):
        self.b.state = "closed"
        with self.assertRaises(UserError):
            self.b.action_make_default()
