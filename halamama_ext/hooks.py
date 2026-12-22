app_name = "halamama_ext"
app_title = "Halamama Extension"
app_publisher = "Tinu Maria"
app_description = "Halamama Customisations"
app_email = "dev4@rakonex.com"
app_license = "mit"

# Fixtures
# --------

fixtures = [
    {
        "doctype": "Custom Field",
        "filters": [
            [
                "dt",
                "in",
                [
                    "Purchase Invoice",
                    "Employee",
                    "Warehouse",
                    "Stock Entry",
                    "Pick List",
                    "Pick List Item",
                    "Item",
                    "Sales Order",
                    "Customer",
                    "Supplier",
                    "Bank Account",
                    "Material Request",
                    "Purchase Order",
                    "Purchase Receipt Item",
                    "Sales Order",
                    "Sales Order Item",
                ],
            ],
            [
                "fieldname",
                "in",
                [
                    "collection_date",
                    "active_warehouse",
                    "allow_access_to_all_warehouses",
                    "is_sub_warehouse",
                    "main_warehouse",
                    "include_in_transaction",
                    "source_warehouse",
                    "destination_warehouse",
                    "material_request",
                    "packed_qty",
                    "is_installable",
                    "installation_type",
                    "installation_level",
                    "installation_section",
                    "installation_team",
                    "sales_channel",
                    "product_images",
                    "resources",
                    "installation_duration",
                    "source",
                    "source_customer_id",
                    "terms_and_conditions",
                    "lead_time_for_delivery",
                    "order_pattern",
                    "cr_number",
                    "holding_company",
                    "business_name",
                    "other_terms",
                    "item_return_policy",
                    "swift_code",
                    "branch",
                    "item_category",
                    "item_sub_category",
                    "attributes_section",
                    "gender",
                    "column_break_89tq9",
                    "age_groups",
                    "departments",
                    "collections",
                    "width",
                    "height",
                    "length",
                    "crm_per_pc",
                    "cost",
                    "responsible",
                    "arabic_title",
                    "material",
                    "recommended_age",
                    "specification",
                    "dimensions",
                    "product_weight",
                    "column_break_spec",
                    "package_dimensions",
                    "package_weight",
                    "enable_product_sync",
                    "active_price_list",
                    "external",
                    "external_wh_id",
                    "consignment_warehouse",
                    "is_consignment",
                    "supplier_pack_list",
                    "consignment_sales_order",
                    "verified_quantity",
                    "external_po_id",
                    "external_po_reference",
                    "sales_channel_order_ref",
                    "sales_channel_order_id",
                    "payment_method",
                    "payment_status",
                    "notes",
                    "remarks",
                    "barcode",
                    "line_item_id",
                    "external_product_id",
                    "product_tags",
                    "image_url",
                    "gift_wrap",
                    "gift_message",
                    "sales_channel_order_status",
                    "custom_sales_channel_address_details",
                    "address_line_1",
                    "address_line_2",
                    "city",
                    "zone",
                    "column_break_sales_channel",
                    "country",
                    "latitude",
                    "longitude",
                    "custom_contact_phone",
                    "custom_contact_email",
                    "oms_order_status",
                    "last_sync_source"
                ],
            ],
        ],
    },
    {
        "doctype": "Role",
        "filters": [
            ["is_custom", "=", 1]
        ],
    },
]

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "halamama_ext",
# 		"logo": "/assets/halamama_ext/logo.png",
# 		"title": "Halamama Extension",
# 		"route": "/halamama_ext",
# 		"has_permission": "halamama_ext.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/halamama_ext/css/halamama_ext.css"
# app_include_js = "/assets/halamama_ext/js/halamama_ext.js"

# include js, css files in header of web template
# web_include_css = "/assets/halamama_ext/css/halamama_ext.css"
web_include_js = [
    "/assets/halamama_ext/js/supplier_registration.js"
]

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "halamama_ext/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
    "Purchase Invoice" : "public/js/purchase_invoice.js",
    "Purchase Order" :"public/js/purchase_order.js",
    "Item": "public/js/item.js",
    "Customer": "public/js/customer.js"

}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "halamama_ext/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "halamama_ext.utils.jinja_methods",
# 	"filters": "halamama_ext.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "halamama_ext.install.before_install"
# after_install = "halamama_ext.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "halamama_ext.uninstall.before_uninstall"
# after_uninstall = "halamama_ext.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "halamama_ext.utils.before_app_install"
# after_app_install = "halamama_ext.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "halamama_ext.utils.before_app_uninstall"
# after_app_uninstall = "halamama_ext.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "halamama_ext.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"halamama_ext.tasks.all"
# 	],
# 	"daily": [
# 		"halamama_ext.tasks.daily"
# 	],
# 	"hourly": [
# 		"halamama_ext.tasks.hourly"
# 	],
# 	"weekly": [
# 		"halamama_ext.tasks.weekly"
# 	],
# 	"monthly": [
# 		"halamama_ext.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "halamama_ext.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "halamama_ext.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "halamama_ext.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["halamama_ext.utils.before_request"]
# after_request = ["halamama_ext.utils.after_request"]

# Job Events
# ----------
# before_job = ["halamama_ext.utils.before_job"]
# after_job = ["halamama_ext.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"halamama_ext.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

