from odoo import fields, models,api


class Subject(models.Model):
    _name = 'subject.model'
    _description = "Subject Model"

    name = fields.Char(string="Subject Name", required=True)
    sub_code = fields.Char(string="Subject Code", required=True)
    min_marks = fields.Integer(string="Minimum_Marks")
    max_marks = fields.Integer(string="Maximum_Marks")


    class_id = fields.Many2many('class.model','subject_class_rel','subject_id','class_id',string="Class")
    course_id = fields.Many2many('student.course','subject_course_rel','subject_id','course_id',string="Course")






