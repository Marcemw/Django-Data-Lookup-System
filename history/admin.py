from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Customer
from .models import Agreement
from .models import Invoice
from .models import CCTransaction
from .models import CCEvent
from .models import List
from .models import Email


# We define the dbs since we didn't use the default primary key.
class CustomerResource(resources.ModelResource):
    class Meta:
        model = Customer
        import_id_fields = ("customer_number",)
        fields = ("customer_number","address_code","customer_suffix","first_name","last_name","job_title",
                  "street_address_1","street_address_2","street_address_3","company_name","city","state_code",
                  "state_name","zip_code","country_code","country_name","phone_number_1","phone_number_2",
                  "phone_number_3","salutation","address_valid","address_entered_date","update_time","email_id",
                  "email_address","email_valid","email_update_date")


class CustomerAdmin(ImportExportModelAdmin):
    resource_class = CustomerResource
    list_display = ("customer_number", "first_name", "last_name")


class AgreementResource(resources.ModelResource):
    class Meta:
        model = Agreement
        import_id_fields = ("order_id",)
        fields = ("order_id","customer_number","agreement_id","agreement_term","agreement_version","item_number",
                  "add_date","version_start_date","term_expiration_date","term_period","agr_id_expiration_date",
                  "billing_status_desc","renewal_flag","unit_price","installment_billing_code","billing_currency",
                  "renewal_price","renewal_inst_billing_code","renewal_number_inst","renewal_price_per_inst",
                  "renewal_service_period","agreement_status_desc","agreement_type","agreement_type_desc","promocode",
                  "promo_choice","order_number","electronic_payment_id")


class AgreementAdmin(ImportExportModelAdmin):
    resource_class = AgreementResource
    list_display = ("customer_number", "agreement_id", "order_id")


# class InvoiceResource(resources.ModelResource):
#     class Meta:
#         model = Invoice
#         import_id_fields = ("pk",)
#         fields = ("order_id","customer_number","agreement_id","agreement_term","doc_id","apply_to_order",
#                   "control_group_date","sequence","due_date","credit_debit","credit_debit_desc","payment_type_desc",
#                   "payment_code","electronic_payment_id","debit_paid","total_debit","total_paid","reverse_amount",
#                   "credit_document_num","credit_type","credit_type_desc","posted","credit_amount",
#                   "installment_billing_code","number_installments","currency","office_number","credit_voucher",
#                   "order_number")


class InvoiceAdmin(ImportExportModelAdmin):
    # resource_class = InvoiceResource
    list_display = ("customer_number", "agreement_id", "order_id", "doc_id", "sequence")


class CCTransactionResource(resources.ModelResource):
    class Meta:
        model = CCTransaction
        import_id_fields = ("cc_transaction_number",)
        fields = ("cc_transaction_number","customer_number","transaction_add_date","transaction_type",
                  "transaction_status","transaction_status_desc","amount","last_date","electronic_payment_id",
                  "office_number","currency","payment_code","payment_type","number_attempts","cc_id","merchant_number",
                  "processor","cc_activity_id","file_id","order_number")


class CCTransactionAdmin(ImportExportModelAdmin):
    resource_class = CCTransactionResource
    list_display = ("customer_number", "cc_transaction_number")


class CCEventResource(resources.ModelResource):
    class Meta:
        model = CCEvent
        import_id_fields = ("cc_transaction_number",)
        fields = ("cc_transaction_number","customer_number","cc_id","transaction_status","cc_activity_id","event_status",
                  "event_creation_date","event_processed_date","cc_response_code","cc_bank_response_code",
                  "vendor_reference","update_date","authorization_code")


class CCEventAdmin(ImportExportModelAdmin):
    resource_class = CCEventResource
    list_display = ("customer_number", "cc_transaction_number")


class ListAdmin(ImportExportModelAdmin):
    list_display = ("customer_number", "email_address")


class EmailAdmin(ImportExportModelAdmin):
    list_display = ("customer_number", "email", "sending_date")


admin.site.register(Customer, CustomerAdmin)
admin.site.register(Agreement, AgreementAdmin)
admin.site.register(Invoice, InvoiceAdmin)
admin.site.register(CCTransaction, CCTransactionAdmin)
admin.site.register(CCEvent, CCEventAdmin)
admin.site.register(List, ListAdmin)
admin.site.register(Email, EmailAdmin)

# Register your models here.
