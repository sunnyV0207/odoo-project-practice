# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestPartnerNickname(TransactionCase):

    def test_nickname_saved(self):
        partner = self.env["res.partner"].create({"name": "Test", "nickname": "T"})
        self.assertEqual(partner.nickname, "T")
