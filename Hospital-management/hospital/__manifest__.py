{
    'name': 'Hospital',
    'version': '18.0.0.0',
    'summary': '',
    'description': "",
    'depends': ['base','website'],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',

        'data/peasants_cron.xml',

        'views/view_doctors_model.xml',
        'views/view_peasants_model.xml',
        'views/view_report_model.xml',
        'views/hospital_page.xml',
        'views/view_leboratory_model.xml',
        'views/res_partner.xml',
        'views/hospital_template.xml',
        'views/hospital_template_labo.xml',
        'views/doc_template.xml',

        'views/appointment_book.xml',

        'views/hospital_doctors.xml',

        'report/invoice_template.xml',
        'report/report_hospital.xml',
        'report/report_invoice_hospital.xml',

        'data/hospital_data.xml',
        'views/hospital_manus.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            "hospital/static/src/js/tst_widget.js",
        ]
    },
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}