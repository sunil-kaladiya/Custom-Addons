from odoo import models, fields

class SchoolClassFee(models.Model):
    _name = 'school.class.fee'
    _description = 'Class Wise Default Fee'

    class_id = fields.Many2one('class.model', required=True)
    fee_amount = fields.Float(string="Default Fee")

    hostel_fee = fields.Float(string="Hostel Fee")