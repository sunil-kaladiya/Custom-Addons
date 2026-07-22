from odoo import models, fields , api


class StudentApplication(models.Model):
    _name = 'student.application'
    _description = 'Student Application'

    name = fields.Char(string='Student Name')
    p_name = fields.Char(string='Parents Name')
    email = fields.Char(string='Email')
    year = fields.Integer(string='Year')
    birth = fields.Date(string='Brith Date')
    gender = fields.Selection([('male', 'Male'),('female', 'Female')])
    address = fields.Text(string="Address")
    class_id = fields.Many2one('class.model',string="Class")
    course_id = fields.Many2one('student.course',string="Course")
    application_date = fields.Date(string="Application Date")
    reg_code = fields.Char(string="Registration Code",readonly=True)

    old_result = fields.Binary(string="Old Result")
    old_result_filename = fields.Char(string="File Name")

    merit_list_ids = fields.One2many('student.merit.list','student_id',string="Merit History")

    status = fields.Selection([
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('waiting', 'Waiting List'),
        ('rejected', 'Rejected')
    ],
        default='pending',
        string="Application Status",
        tracking=True)

    @api.model
    def create(self, vals):
        if not vals.get('reg_code'):
            count = self.search_count([]) + 1

            vals['reg_code'] = (
                f"REG{fields.Date.today().year}{count:03}"
            )

        return super().create(vals)

    def action_reject(self):
        self.status = 'rejected'

    def action_waiting(self):
        self.write({
            'status': 'waiting',
        })
        self.env['student.merit.list'].create({
            'student_id': self.id,
            'reg_code': self.reg_code,
            'status':'waiting',
            'merit_type':'waiting',
        })

    def action_appr(self):
        self.write({
            'status': 'approved',
        })

        self.env['student.merit.list'].create({
            'student_id': self.id,
            'reg_code': self.reg_code,
        })
        self.env['students.model'].create({

            'name': self.name,
            'p_name':self.p_name,
            'reg_code': self.reg_code,
            'email': self.email,
            'birth': self.birth,
            'gender': self.gender,
            'address': self.address,
            'class_id': self.class_id.id,
            'course_id': self.course_id.id,
        })