from odoo import fields, models, api



class ProductTemplate(models.Model):
    _inherit = 'product.template'

    brand_id = fields.Many2one('product.brand',string='Brand')










class ProductAtt(models.Model):
    _inherit = 'product.attribute'



    brand_id = fields.Many2one('product.brand',string='Brand')






