from odoo import fields, models,api


class Marksheet(models.Model):
    _name = 'result.model'
    _description = "Result Model"

    mark = fields.Integer(string="Total marks",default=100)
    pass_mark = fields.Integer(string="Passing marks",default=30)
    sub_mark = fields.Integer(string="Marks obtained")
    result = fields.Selection([("pass", 'Pass'), ("fail", 'Fail')], string="Result",compute="_compute_status_marks")
    char_id = fields.Char(string="character",compute = '_compute_char_mark')

    stud_id = fields.Many2one('students.model', string='Student')

    subj_ids = fields.Many2one('subject.model',string='Subjects')

    course_id = fields.Many2one('student.course',related='stud_id.course_id',store=True,readonly=True)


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

    @api.onchange('stud_id')
    def _onchange_student_id(self):
        self.subj_ids = False

        if self.stud_id and self.stud_id.course_id:
            return {
                'domain': {
                    'subj_ids': [
                        ('course_id', 'in', [self.stud_id.course_id.id])
                    ]
                }
            }













