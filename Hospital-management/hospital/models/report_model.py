from odoo import fields, models


class ReportModel(models.Model):
    _name = 'report.model'
    _description = "Report Model"

    name = fields.Char(string="Report", required=True)
    peasants_id = fields.Integer(string="Id",default=1)
    blood = fields.Char(string="Blood group",required=True)

    peasant_ids =    fields.One2many(comodel_name='peasants.model', inverse_name='report_ids', string='peasants')