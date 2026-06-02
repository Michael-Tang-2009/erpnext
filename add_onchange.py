import json

# Read the JSON file
with open(r'd:\Projects\ERPNext\frappe-bench\apps\erpnext\erpnext\selling\doctype\sales_order\sales_order.json', 'r') as f:
    data = json.load(f)

# Find the accounting_currency field and add the onchange property
fields = data['fields']
for field in fields:
    if field.get('fieldname') == 'accounting_currency':
        field['onchange'] = 'cur_frm.cscript.on_change_accounting_currency'
        break

# Write the modified JSON back to the file
with open(r'd:\Projects\ERPNext\frappe-bench\apps\erpnext\erpnext\selling\doctype\sales_order\sales_order.json', 'w') as f:
    json.dump(data, f, indent=1)

print("Successfully added onchange property to accounting_currency field")
