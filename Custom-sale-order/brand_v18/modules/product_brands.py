from odoo import fields, models, api


class ProductBrand(models.Model):
    _name = 'product.brand'
    _description = 'Product Brand'

    name = fields.Char(string='Brand Name', required=True)
    image = fields.Image(string='Brand Logo')
    active = fields.Boolean(string='Active', default=True)
    com_name = fields.Char(string='Company Name', required=True)

    start_date = fields.Date(string="Start Date")

    product_ids = fields.One2many('product.template','brand_id',string='Products')













