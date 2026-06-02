# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestCurrencyAccountMapping(FrappeTestCase):
	"""Test cases for Currency Account Mapping"""

	def setUp(self):
		"""Set up test data"""
		self.company = frappe.db.get_value("Company", filters={"is_group": 0}, limit=1)
		if not self.company:
			frappe.new_doc("Company", company_name="Test Company", abbr="TC").insert()
			self.company = "Test Company"

	def test_currency_account_mapping_creation(self):
		"""Test creating a currency account mapping"""
		mapping = frappe.new_doc("Currency Account Mapping")
		mapping.company = self.company
		mapping.currency = "USD"
		# Account will be selected during actual setup
		mapping.insert()

		# Verify the mapping was created
		db_mapping = frappe.get_doc("Currency Account Mapping", mapping.name)
		self.assertEqual(db_mapping.company, self.company)
		self.assertEqual(db_mapping.currency, "USD")

	def test_autoname(self):
		"""Test that name is auto-generated as 'USD - Company'"""
		mapping = frappe.new_doc("Currency Account Mapping")
		mapping.company = self.company
		mapping.currency = "USD"
		mapping.insert()

		# Name should be "USD - Company"
		expected_name = f"USD - {self.company}"
		self.assertEqual(mapping.name, expected_name)
