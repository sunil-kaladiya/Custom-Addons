{
    'name': 'School Configuration',
    'version': '18.0.0.0',
    'summary': 'School Configuration',
    'description': "School Configuration",
    'depends': ['base','web','website','mail'],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',

        'data/school_configuration.xml',

        'reports/student_fee_receipt.xml',
        'reports/student_fee_template.xml',

        'views/school_management_menu.xml',

        'views/school_employee.xml',
        'views/religion.xml',
        'views/division.xml',
        'views/languages.xml',
        'views/hobby.xml',
        'views/subjects.xml',
        'views/classroom.xml',
        'views/student.xml',
        'views/attendance.xml',
        'views/student_result.xml',
        'views/leave_request.xml',

        'views/school_class_fee.xml',
        'views/school_student_fee.xml',
        'views/school_transport_fee.xml',
        'views/hostel_management.xml',
        'views/hostel_management.xml',
        'views/student_course.xml',
        'views/student_application.xml',
        'views/student_merit_list.xml',

        'views/student_registration_template.xml',
        'views/student_application_template.xml',
        'views/merit_list_template.xml',
        'views/student_template.xml',
        'views/student_portal_templates.xml',
        'views/student_fee_template.xml',

        'wizard/employee_leave_wizard.xml',
        'wizard/student_attendance.xml',

    ],
    "assets": {
        'web.assets_frontend': [

             'school_configuration/static/src/js/merit_list.js',
             # 'school_configuration/static/src/xml/merit_list.xml',
            'school_configuration/static/src/scss/student.css',
            'school_configuration/static/src/js/student_filter.js',

        ],
        'web.assets_backend': [

        ],
    },
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}