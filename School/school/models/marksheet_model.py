from odoo import fields, models,api


class Marksheet(models.Model):
    _name = 'marksheet.model'
    _description = "Marksheet Model"
    #
    #
    # @api.depends('result')
    # def check_marks(self):
    #     for rec in self:
    #         if rec.sub_mark <= 40:



    mark = fields.Integer(string="Total marks", related="subj_ids.marks")
    pass_mark = fields.Integer(string="Passing marks",default=30)
    sub_mark = fields.Integer(string="Marks obtained")
    result = fields.Selection([("pass", 'Pass'), ("fail", 'Fail')], string="Result",compute="_compute_status_marks")
    char_id = fields.Char(string="character",compute = '_compute_char_mark')


    subj_ids = fields.Many2one(comodel_name="subjects.model", string="Subject")
    results_id = fields.Many2one(comodel_name="result.model", string="Result")

    @api.depends('sub_mark')
    def _compute_status_marks(self):
        for rec in self:
            if rec.sub_mark >= 30:
                rec.result = "pass"
            elif rec.sub_mark <= 30:
                rec.result = "fail"
            else:
                rec.result = 0


    @api.depends('sub_mark','mark')
    def _compute_char_mark(self):
        for rec in self:
            if rec.mark & rec.sub_mark:
                  rec.char_id = (f"{rec.mark}/{rec.sub_mark}")
            else:
                rec.char_id = 0

    @api.onchange('subj_ids.marks')
    def onchange_marks_id(self):
        for rec in self:
            check_marks = ''
            if rec.subj_ids.marks:
                check_marks = rec.subj_ids.marks
            rec.mark = check_marks











