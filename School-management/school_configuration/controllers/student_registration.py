from odoo import http
from odoo.http import request
import base64



class StudentRegistrationController(http.Controller):

    @http.route('/application',type='http',auth='public',website=True)
    def student_registration_form(self, **kw):
        classes = request.env['class.model'].sudo().search([])
        courses = request.env['student.course'].sudo().search([])
        return request.render(
            'school_configuration.student_registration_page',
            {
                'classes': classes,
                'courses': courses
            }
        )

    @http.route('/student/submit',type='http',auth='public',website=True,csrf=False)
    def student_application_submit(self, **kw):
        file = kw.get('old_result')

        file_data = False
        filename = False

        if file:
            file_data = base64.b64encode(
                file.read()
            )
            filename = file.filename

        student = request.env['student.application'].sudo().create({
            'name': kw.get('name'),
            'p_name': kw.get('p_name'),
            'email': kw.get('email'),
            'year': kw.get('year'),
            'birth': kw.get('birth'),
            'gender': kw.get('gender'),
            'address': kw.get('address'),
            'old_result': file_data,
            'old_result_filename': filename,

            'class_id': int(kw.get('class_id'))
            if kw.get('class_id') else False,

            'course_id': int(kw.get('course_id'))
            if kw.get('course_id') else False,

        })

        return request.render(
            'school_configuration.student_success_page',
            {
                'student': student
            }
        )

    @http.route('/student/status',type='http', auth='public',website=True)
    def student_status_page(self):
        return request.render(
            'school_configuration.student_status_search_page'
        )

    @http.route('/student/status/result',type='http',auth='public',website=True)
    def student_status_result(self, **kw):
        reg_code = kw.get('reg_code')

        student = request.env['student.application'].sudo().search([
            ('reg_code', '=', reg_code)], limit=1)

        return request.render(
            'school_configuration.student_status_result_page',
            {
                'student': student
            }
        )

    @http.route('/merit/list',type='http',auth='public',website=True)
    def merit_list_page(self, **kw):

        courses = request.env['student.course'].sudo().search([])

        return request.render('school_configuration.merit_list_template',
            {
                'courses': courses
            }
        )


    @http.route('/merit/json',type='json',auth='public',website=True)
    def merit_json(self,merit_type=None,course_id=None):
        domain = []

        if merit_type:
            domain.append(
                ('merit_type', '=', merit_type)
            )

        if course_id:
            domain.append(
                ('course_id', '=', int(course_id))
            )

        merits = request.env['student.merit.list'].sudo().search(domain)

        data = []

        for m in merits:
            data.append({

                'reg_code': m.reg_code,

                'name': m.student_id.name,

                'course': m.course_id.name,

                'merit_type': m.merit_type,

                'merit_date': str(m.merit_date),

                'status': m.status,

            })

        return data

    @http.route('/student', type="http", auth="public", website=True)
    def students_list(self, **kw):
        student = request.env['students.model']
        students = student.search([])
        courses = request.env['student.course'].sudo().search([])
        classes = request.env['class.model'].sudo().search([])

        return request.render("school_configuration.students_custom", {
            'students': students,
            'courses': courses,
            'classes':classes,

        })

    @http.route('/student/<int:stud_id>', type="http", auth="public", website=True)
    def students_details(self, stud_id, **kw):
        student = request.env['students.model']
        students = student.browse(stud_id)
        return request.render("school_configuration.students_details", {
            'students': students,
        })

    @http.route('/student/filter', type='json', auth='public', website=True)
    def student_filter(self, class_id=None, course_id=None):

        domain = []

        if class_id:
            domain.append(('class_id', '=', int(class_id)))

        if course_id:
            domain.append(('course_id', '=', int(course_id)))

        students = request.env['students.model'].sudo().search(domain)

        data = []

        for stu in students:
            data.append({
                'id': stu.id,
                'name': stu.name,
                'parent_name': stu.p_name,
                'class_name': stu.class_id.name,
                'course_name': stu.course_id.name,
            })

        return data


    @http.route('/student-fees', auth='user', website=True)
    def student_fee_list(self, **kw):

        fees = request.env['school.student.fee'].sudo().search([])

        return request.render(
            'school_configuration.student_fee_list_template',
            {
                'fees': fees
            }
        )

    @http.route('/student-fee/<int:fee_id>', auth='user', website=True)
    def student_fee_detail(self, fee_id, **kw):

        fee = request.env['school.student.fee'].sudo().browse(fee_id)

        return request.render(
            'school_configuration.student_fee_detail_template',
            {
                'fee': fee
            }
        )

    @http.route('/student-fee/update/<int:fee_id>',type='http',auth='user',methods=['POST'],website=True)
    def update_student_fee(self, fee_id, **post):

        fee = request.env['school.student.fee'].sudo().browse(fee_id)

        fee.write({
            'aca_year': post.get('aca_year'),
            'py_code': post.get('py_code'),
            'fee_amount': float(post.get('fee_amount', 0)),
            'exam_fee': float(post.get('exam_fee', 0)),
            'other_fee': float(post.get('other_fee', 0)),
            'amo_pay': float(post.get('amo_pay', 0)),
            'payment_mode': post.get('payment_mode'),
            'transport': bool(post.get('transport')),
            'transport_fee': float(post.get('transport_fee', 0)),
            'hostel': bool(post.get('hostel')),
            'hos_fee': float(post.get('hos_fee', 0)),
        })

        return request.redirect('/student-fee/%s' % fee.id)

    @http.route('/student-fee/new', auth='user', website=True)
    def student_fee_new(self, **kw):

        students = request.env['students.model'].sudo().search([])
        classes = request.env['class.model'].sudo().search([])

        return request.render(
            'school_configuration.student_fee_create_template',
            {
                'students': students,
                'classes': classes,
            }
        )

    @http.route('/student-fee/create',type='http',auth='user',methods=['POST'],website=True)
    def student_fee_create(self, **post):
        class_fee = request.env['school.class.fee'].sudo().search([
            ('class_id', '=', int(post.get('class_id')))
        ], limit=1)

        vals = {
            'student_id': int(post.get('student_id')),
            'class_id':int(post.get('class_id')),
            'p_date':post.get('pay_date'),
            'aca_year': post.get('aca_year'),
            'py_code': post.get('py_code'),
            'fee_amount': class_fee.fee_amount,
            'exam_fee': float(post.get('exam_fee', 0)),
            'other_fee': float(post.get('other_fee', 0)),
            'transport': bool(post.get('transport')),
            'transport_fee': float(post.get('transport_fee', 0)),
            'hostel': bool(post.get('hostel')),
            'hos_fee': float(post.get('hos_fee', 0)),
         }

        if post.get('hostel'):
            vals.update({
                'hostel': True,
                'hos_fee': class_fee.hostel_fee,
            })

        if post.get('transport'):
            km = int(post.get('transport_km', 0))

            transport_fee = request.env['school.transport.fee'].sudo().search(
                    [('k_miter', '>=', km)],
                order='k_miter asc',
                limit=1
            )

            vals.update({
                'transport': True,
                'transport_km': km,
                'transport_fee': transport_fee.fee_amount if transport_fee else 0,
            })


        request.env['school.student.fee'].sudo().create(vals)

        return request.redirect('/student-fees')























    # @http.route('/merit/<string:merit_type>',type='json',auth='public',website=True)
    # def merit_json(self, merit_type=None,course_id=None, **kw):
    #     merits = request.env['student.merit.list'].sudo().search([
    #         ('merit_type', '=', merit_type)
    #     ])
    #
    #     # if course_id:
    #     #     merits.append(
    #     #         ('course_id', '=', int(course_id))
    #     #     )
    #
    #     data = []
    #
    #     for m in merits:
    #         data.append({
    #             'merit_no': m.merit_no,
    #             'name': m.student_id.name,
    #             'course': m.course_id.name,
    #             'merit_type': m.merit_type,
    #             'merit_date': str(m.merit_date),
    #             'status': m.status,
    #         })
    #
    #     return data











    # @http.route('/merit/<string:merit_type>',type='http',auth='public',website=True)
    # def merit_page(self, merit_type=None, **kw):
    #     merits = request.env['student.merit.list'].sudo().search([
    #         ('merit_type', '=', merit_type)
    #     ])
    #
    #     title = dict(
    #         round1='Round 1 Merit List',
    #         round2='Round 2 Merit List',
    #         round3='Round 3 Merit List',
    #         waiting='Waiting List'
    #     ).get(merit_type)
    #
    #     return request.render(
    #         'school_configuration.merit_list_template',
    #         {
    #             'merits': merits,
    #             'title': title
    #         }
    #     )

    # @http.route('/merit/<string:merit_type>',type='json',auth='public',website=True)
    # def merit_page(self, merit_type=None, **kw):
    #
    #     merits = request.env['student.merit.list'].sudo().search([
    #         ('merit_type', '=', merit_type)
    #     ])
    #
    #     data = []
    #
    #     for m in merits:
    #         data.append({
    #
    #             'merit_no': m.merit_no,
    #             'name': m.student_id.name,
    #             'course': m.course_id.name,
    #             'merit_type': m.merit_type,
    #             'merit_date': str(m.merit_date),
    #             'status': m.status,
    #
    #         })
    #
    #     return data








    # @http.route('/student/application',type='http',auth='public',website=True )
    # def student_search_page(self, **kw):
    #     students = []
    #     reg_code = kw.get('reg_code')
    #
    #     if reg_code:
    #         students = request.env['students.model'].sudo().search([('reg_code', '=', reg_code)])
    #
    #     return request.render(
    #         'school_configuration.student_search_template',
    #         {
    #             'students': students,
    #             'reg_code': reg_code,
    #         }
    #     )

    # @http.route(
    #     '/student/submit',
    #     type='http',
    #     auth='public',
    #     website=True,
    #     methods=['POST']
    # )
    # def student_submit(self, **kw):
    #
    #     file = kw.get('old_result')
    #
    #     file_data = False
    #     filename = False
    #
    #     if file:
    #         file_data = base64.b64encode(
    #             file.read()
    #         )
    #
    #         filename = file.filename
    #
    #     student = request.env['student.application'].sudo().create({
    #         'name': kw.get('name'),
    #         'old_result': file_data,
    #         'old_result_filename': filename,
    #
    #     })
    #
    #     return request.render(
    #         'student_management.student_success_page',
    #         {
    #             'student': student
    #         }
    #     )