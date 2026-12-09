{
    "name": "Fanny - Factura sin título PROFORMA",
    "version": "18.0.1.0.0",
    "category": "Accounting",
    "summary": "Quita la palabra PROFORMA del PDF de factura",
    "description": "Odoo 18 genera una proforma de sustitución cuando una factura publicada no tiene su PDF guardado. Este módulo elimina el título PROFORMA de la plantilla.",
    "author": "Xtendoo",
    "license": "LGPL-3",
    "depends": ["account"],
    "data": ["views/report_invoice.xml"],
    "installable": True,
    "application": False,
}
