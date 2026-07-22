from odoo import models, fields


class StudentMeritList(models.Model):
    _name = 'student.merit.list'
    _description = 'Student Merit List'
    _rec_name = 'student_id'


    student_id = fields.Many2one('student.application',string="Student",required=True)

    reg_code = fields.Char( string="Registration No")

    merit_type = fields.Selection([
        ('round1', 'Round 1'),
        ('round2', 'Round 2'),
        ('round3', 'Round 3'),
        ('waiting', 'Waiting List')
    ],string="Merit Round")

    merit_date = fields.Date(string="Merit Date",default=fields.Date.today)

    status = fields.Selection([
        ('selected', 'Selected'),
        ('waiting', 'Waiting'),
        ('rejected', 'Rejected')
    ],
    default='selected',
    string="Status")

    remarks = fields.Text(string="Remarks")

    course_id = fields.Many2one('student.course',related='student_id.course_id', store=True)

    percentage = fields.Float( string="Percentage")
