# Copyright (c) 2025, Guilherme and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document



class LibraryTransaction(Document):
	def before_submit(self):
		if self.transaction_type == "Issue":
			if frappe.db.exists(
				"Library Transaction",
				{
					"library_member": self.library_member,
					"book": self.book,
					"transaction_type": "Issue",
					"docstatus": 1,
				},
			):
				frappe.throw(
					("This member has already issued this book and has not returned it yet.")
				)

		if self.transaction_type == "Return":
			if frappe.db.exists(
				"Library Transaction",
				{
					"library_member": self.library_member,
					"book": self.book,
					"transaction_type": "Issue",
					"docstatus": 1,
				},
			):
				frappe.throw(
					("This member has already issued this book and has not returned it yet.")
				)

	def validate(self):
		if self.transaction_type == "Return":
			issue_transaction = frappe.get_all(
				"Library Transaction",
				filters={
					"library_member": self.library_member,
					"book": self.book,
					"transaction_type": "Issue",
					"docstatus": 1,
				},
				limit_page_length=1,
			)
			if not issue_transaction:
				frappe.throw(
					("No active issue transaction found for this member and book.")
				)	

