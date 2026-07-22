from odoo import fields, models, api


class Students(models.Model):
    _name = 'students.model'
    _description = "Students Model"
    _order = "roll asc"
    _rec = "name"

    teacher_id = fields.Many2one('teachers.model',"Teacher")


    roll= fields.Integer(string="RollNo", required=True)
    name = fields.Char(string="Name", required=True)
    gender = fields.Selection([("male", 'Male'), ("female", 'Female')], string="Gender")
    year = fields.Integer(string="Year")
    eno_no = fields.Char(string="Enrollment No", compute="_compute_environment_no_id" )
    attendance = fields.Float(string="Attendance %")
    color = fields.Char("Color")
    pro = fields.Integer('pro')
    click = fields.Char('chek')

    # subject_ids = fields.Many2many('subjects.model','rel_student_id_subject_id','student_id','subject_id',string="Subjects")

    result_id = fields.One2many(comodel_name='result.model', inverse_name='student_id', string='Student')
    class_id =fields.Many2one('class.model',string="Class")
    # class_st = fields.Char(related="class_id.std")

    @api.depends('year','roll')
    def _compute_environment_no_id(self):
        for rec in self:
            if rec.year &  rec.roll:
                rec.eno_no = (f"{rec.year}{rec.roll}")
            else:
                rec.eno_no = 0

    def my_python_method(self):
        for rec in self:
            # your logic here
            print("Button clicked from widget")
        return True
    
    # @api.onchange("year")
    # def _onchange_year(self):
    #     for rec in self:
    #         rec