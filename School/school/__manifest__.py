{
    'name': 'School Managment',
    'version': '18.0.0.0',
    'summary': 'Student Management',
    'description': "Student Management",
    'depends': ['base','web','website'],
    'data': [
            'security/groups.xml',
            'security/ir.model.access.csv',
            'security/record_rules.xml',


            'views/teachers_views.xml',
            'views/student_views.xml',
            'views/subjects_views.xml',
            'views/marksheet_views.xml',
            'views/result_views.xml',
            'views/class_views.xml',
            'views/user_model.xml',

            'views/school_dashboard_menu.xml',

            'views/school_template.xml',

            'views/school_manu_views.xml',

            'data/corn.xml',

            'views/res_partner.xml',
    ],
    "assets": {
        'web.assets_frontend': [
            "school/static/src/scss/student.css",
            "school/static/src/scss/dashboard.css",

        ],
        'web.assets_backend': [

            "school/static/src/js/user_api.xml",
            "school/static/src/js/user_api.js",


            # "school/static/src/dashboard/dashboard.js",
            # "school/static/src/dashboard/dashboard.xml",
            #
            # "school/static/src/js/color_picker_widget.js",
            # "school/static/src/js/color_picker_widget.xml",
            #
            # "school/static/src/js/integer_progress_widget.js",
            # "school/static/src/js/integer_progress_widget.xml",
            #
            # "school/static/src/js/orm.js",
            # "school/static/src/js/orm.xml",


        ],
    },
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}