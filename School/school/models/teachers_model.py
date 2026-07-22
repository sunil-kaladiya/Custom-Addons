from odoo import fields, models


class Teachers(models.Model):
    _name = 'teachers.model'
    _description = "Teachers Model"
    _order = "tech_id asc"

    tech_id = fields.Integer(string="Teachers_Id")
    name = fields.Char(string="Name", required=True)
    gender = fields.Selection([("0", 'Male'), ("1", 'Female')], string="Gender")
    student_ids = fields.One2many('students.model','teacher_id','Students')
    result_id = fields.One2many('result.model', 'teacher_id', string='Teacher')

    class_id = fields.Many2one('class.model', string="Class")
    user_id = fields.Many2one('res.users', string="Related User")


    # subjects_ids = fields.Many2many('subjects.model','rel_teacher_id_subject_id','teacher_id','subject_id',string="Subject")
