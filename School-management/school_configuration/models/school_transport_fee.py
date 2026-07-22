from odoo import models, fields

class SchoolTransportFee(models.Model):
    _name = 'school.transport.fee'
    _description = 'KiloMiter Wise Default Fee'

    k_miter = fields.Integer(string="Kilo Miter")
    fee_amount = fields.Float(string="Default Fee")