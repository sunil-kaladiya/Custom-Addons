from odoo import fields, models,api


class Subjects(models.Model):
    _name = 'subjects.model'
    _description = "Subjects Model"

    name = fields.Char(string="Subject Name", required=True)
    sub_code = fields.Char(string="Subject Code", required=True)
    marks = fields.Integer(string="Marks")

    marks_ids = fields.One2many(comodel_name='marksheet.model', inverse_name='subj_ids', string='Subject')

    #marks = fields.Integer(string="Subject Code",default=1)


    # @api.onchange('marks_ids')
    # def onchange_mark_id(self):
    #     for rec in self:
    #         check_mark = ''
    #         if rec.marks_ids:
    #             check_mark = rec.marks_ids.marks
    #         rec.marks = check_mark








