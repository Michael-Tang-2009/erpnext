# Copyright (c) 2026, Frappe Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

import frappe
from frappe.model.document import Document


class CurrencyAccountMapping(Document):
	"""
	Maps each currency to its corresponding accounting accounts for
	payables (creditors), rounding adjustments, and tax rounding adjustments.
	"""

	pass
