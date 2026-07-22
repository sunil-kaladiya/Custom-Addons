from odoo import fields, models, api
from odoo.exceptions import ValidationError
from datetime import date

class Students(models.Model):
    _name = 'students.model'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = "Students Model"
    _order = "roll asc"
    _rec = "name"


    roll= fields.Integer(string="RollNo")
    name = fields.Char(string="Student Full Name", required=True)
    p_name = fields.Char(string="Parents Name", required=True)
    image_1920 = fields.Image(" ")

    gender = fields.Selection([("male", 'Male'), ("female", 'Female')], string="Gender")
    eno_no = fields.Char(string="Enrollment No", compute="_compute_environment_no_id",readonly=True)
    birth = fields.Date(string="Date of Birth",required=True)
    b_place = fields.Char(string="Brith Place")
    age = fields.Integer(string='Age',compute='_compute_age',readonly=True,store=True)
    address = fields.Char(string="Address", required=True)

    year = fields.Integer(string="Year")
    email = fields.Char(string='Email',required=True)

    old_school = fields.Boolean(string='Old School?')
    old_school_id = fields.Char(string='Old School Name')
    old_school_address = fields.Char(string='Old School Address')
    old_school_result = fields.Char(string='Result Attach')

    class_id = fields.Many2one('class.model', string='Class')
    course_id = fields.Many2one('student.course', string='Course')
    division_id = fields.Many2one('division.model', string='Division')
    tongue_id = fields.Many2one('languages.model', string='Mother Tongue')
    religion_id = fields.Many2one('religion.model', string='Religion')

    attend_ids = fields.One2many('school.attendance','stud_id',string='Attendance')
    result_ids = fields.One2many('result.model', 'stud_id', string='Result')
    total_marks = fields.Float(string="Total Marks", compute="_compute_result")
    percentage = fields.Float(string="Percentage", compute="_compute_result")

    hobby_ids = fields.Many2many('hobby.model','student_hobby_rel','student_id','hobby_id', string='Hobby')
    lunge_ids = fields.Many2many('languages.model','student_language_rel','student_id','languages_id', string='Languages Known')

    reg_code = fields.Char(string="Registration Code",readonly=True,copy=False)
    merit_list_ids = fields.One2many('student.merit.list','student_id')

    @api.depends('email')
    def _check_email(self):
        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        for rec in self:
            if rec.email:
                if not rec.match(email_pattern, rec.email):
                    raise ValidationError(
                        "Please enter a valid email address."
                    )

    @api.depends('year', 'roll')
    def _compute_environment_no_id(self):
        for rec in self:
            if rec.year and rec.roll:
                rec.eno_no = (f"{rec.year}{rec.roll}")
            else:
                rec.eno_no = 0

    @api.depends('birth')
    def _compute_age(self):
        today = date.today()
        for rec in self:
            if rec.birth:
                rec.age = (today.year - rec.birth.year- ((today.month, today.day)
                                < (rec.birth.month, rec.birth.day)))
            else:
                rec.age = 0

    def action_open_attendance_wizard(self):
        return {
            'name': 'Attendance Wizard',
            'type': 'ir.actions.act_window',
            'res_model': 'student.attendance.wizard',
            'view_mode': 'form',
            'target': 'new',

            'context': {
                'default_student_id': self.id,
            }
        }

    @api.depends('result_ids.sub_mark')
    def _compute_result(self):
        for rec in self:
            total = 0
            max_total = 0

            for line in rec.result_ids:
                total += line.sub_mark
                max_total += line.mark

            rec.total_marks = total

            if max_total > 0:
                rec.percentage = (total / max_total) * 100
            else:
                rec.percentage = 0





