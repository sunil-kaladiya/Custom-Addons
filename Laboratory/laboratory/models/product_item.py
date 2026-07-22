from odoo import fields, models



class ProductTemplate(models.Model):
    _inherit = 'product.template'

    custom_name = fields.Char("No",default='none')









