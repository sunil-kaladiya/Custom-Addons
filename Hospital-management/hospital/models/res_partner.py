from odoo import fields, models


class PartnerModel(models.Model):
    _inherit = 'peasants.model'


    doc = fields.Char(string='doctors')
    family = fields.Char(string="Family")
    j_date = fields.Date(string="Admin date")



