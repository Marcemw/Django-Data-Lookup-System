from django.db import models


# Create your models here.
class Customer(models.Model):
    customer_number = models.CharField(max_length=20, primary_key=True)
    address_code = models.CharField(max_length=8)
    customer_suffix = models.CharField(max_length=50)
    first_name = models.CharField(max_length=40)
    last_name = models.CharField(max_length=40)
    job_title = models.CharField(max_length=60)
    street_address_1 = models.CharField(max_length=140)
    street_address_2 = models.CharField(max_length=140)
    street_address_3 = models.CharField(max_length=140)
    company_name = models.CharField(max_length=80)
    city = models.CharField(max_length=80)
    state_code = models.CharField(max_length=3)
    state_name = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=9)
    country_code = models.CharField(max_length=3)
    country_name = models.CharField(max_length=100)
    phone_number_1 = models.CharField(max_length=25)
    phone_number_2 = models.CharField(max_length=25)
    phone_number_3 = models.CharField(max_length=25)
    salutation = models.CharField(max_length=30)
    address_valid = models.CharField(max_length=1)
    address_entered_date = models.DateTimeField()
    update_time = models.DateTimeField()
    email_id = models.CharField(max_length=20)
    email_address = models.CharField(max_length=254)
    email_valid = models.CharField(max_length=1)
    email_update_date = models.DateTimeField()

    # class Meta:
    #     managed = False # Django won't make changes in the DB.
    #     db_table = 'IGACustomers'


class Agreement(models.Model):
    order_id = models.CharField(max_length=20, primary_key=True)
    customer_number = models.CharField(max_length=20)
    agreement_id = models.CharField(max_length=20)
    agreement_term = models.IntegerField()
    item_number = models.CharField(max_length=16)
    add_date = models.DateTimeField()
    version_start_date = models.DateTimeField()
    term_expiration_date = models.DateTimeField()
    term_period = models.IntegerField()
    agr_id_expiration_date = models.DateTimeField()
    billing_status_desc = models.CharField(max_length=128)
    renewal_flag = models.CharField(max_length=1)
    unit_price = models.FloatField()
    installment_billing_code = models.CharField(max_length=3)
    billing_currency = models.CharField(max_length=3)
    renewal_price = models.FloatField()
    renewal_inst_billing_code = models.CharField(max_length=3)
    renewal_number_inst = models.IntegerField()
    renewal_price_per_inst = models.FloatField()
    renewal_service_period = models.CharField(max_length=6)
    agreement_status_desc = models.CharField(max_length=30)
    agreement_type = models.CharField(max_length=1)
    agreement_type_desc = models.CharField(max_length=128)
    promocode = models.CharField(max_length=16)
    promo_choice = models.CharField(max_length=16)
    order_number = models.CharField(max_length=34)
    electronic_payment_id = models.CharField(max_length=20)

    # class Meta:
    #     managed = False
    #     db_table = 'IGAAgreementsAll'


class Invoice(models.Model):
    order_id = models.CharField(max_length=20)
    customer_number = models.CharField(max_length=20)
    agreement_id = models.CharField(max_length=20)
    agreement_term = models.IntegerField()
    doc_id = models.CharField(max_length=20)
    apply_to_order = models.CharField(max_length=20)
    control_group_date = models.DateTimeField()
    sequence = models.IntegerField()
    due_date = models.DateTimeField()
    credit_debit = models.CharField(max_length=1)
    credit_debit_desc = models.CharField(max_length=100)
    payment_type_desc = models.CharField(max_length=100)
    payment_code = models.CharField(max_length=6)
    electronic_payment_id = models.CharField(max_length=20)
    debit_paid = models.CharField(max_length=1)
    total_debit = models.FloatField()
    total_paid = models.FloatField()
    reverse_amount = models.FloatField()
    credit_document_num = models.CharField(max_length=34)
    credit_type = models.CharField(max_length=1)
    credit_type_desc = models.CharField(max_length=100)
    posted = models.CharField(max_length=1)
    credit_amount = models.FloatField(null=True)
    installment_billing_code = models.CharField(max_length=3)
    number_installments = models.IntegerField()
    currency = models.CharField(max_length=3)
    office_number = models.CharField(max_length=3)
    credit_voucher = models.CharField(max_length=34)
    order_number = models.CharField(max_length=34)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["doc_id", "sequence", "credit_debit"],
                name="pkin"
            )
        ]

        # managed = False
        # db_table = 'IGAInvoicesAll'


class CCTransaction(models.Model):
    cc_transaction_number = models.CharField(max_length=20, primary_key=True)
    customer_number = models.CharField(max_length=20)
    transaction_add_date = models.DateTimeField(null=True)
    transaction_type = models.CharField(max_length=20)
    transaction_status = models.CharField(max_length=20)
    transaction_status_desc = models.CharField(max_length=20)
    amount = models.FloatField()
    last_date = models.DateTimeField(null=True)
    electronic_payment_id = models.CharField(max_length=20)
    office_number = models.CharField(max_length=20)
    currency = models.CharField(max_length=20)
    payment_code = models.CharField(max_length=20)
    payment_type = models.CharField(max_length=20)
    number_attempts = models.IntegerField()
    cc_id = models.CharField(max_length=20)
    merchant_number = models.CharField(max_length=20)
    processor = models.CharField(max_length=20)
    cc_activity_id = models.CharField(max_length=20)
    file_id = models.CharField(max_length=20)
    order_number = models.CharField(max_length=20, null=True)

    # class Meta:
    #     managed = False
    #     db_table = 'IGACCtransactions'


class CCEvent(models.Model):
    cc_transaction_number = models.CharField(max_length=20, primary_key=True)
    customer_number = models.CharField(max_length=20)
    cc_id = models.CharField(max_length=20)
    transaction_status = models.CharField(max_length=1)
    cc_activity_id = models.CharField(max_length=20)
    event_status = models.CharField(max_length=1, null=True)
    event_creation_date = models.DateTimeField(null=True)
    event_processed_date = models.DateTimeField(null=True)
    cc_response_code = models.CharField(max_length=80, null=True)
    cc_bank_response_code = models.CharField(max_length=80, null=True)
    vendor_reference = models.CharField(max_length=80, null=True)
    update_date = models.DateTimeField(null=True)
    authorization_code = models.CharField(max_length=36, null=True)

    # class Meta:
    #     managed = False
    #     db_table = 'IGACCevents'


class List(models.Model):
    customer_number = models.CharField(max_length=20)
    email_id = models.CharField(max_length=20)
    email_address = models.CharField(max_length=254)
    list_code = models.CharField(max_length=8)
    list_desc = models.CharField(max_length=40)
    email_status = models.CharField(max_length=1)
    email_status_desc = models.CharField(max_length=100)
    list_source = models.CharField(max_length=8)
    list_original_source = models.CharField(max_length=8)
    owning_org = models.CharField(max_length=3)
    date_add = models.DateTimeField()

    # class Meta:
    #     managed = False
    #     db_table = 'IGALists'


class Email(models.Model):
    customer_number = models.CharField(max_length=20)
    email = models.CharField(max_length=254)
    action = models.CharField(max_length=20)
    sending_date = models.DateTimeField()
    extended_attributes = models.CharField(max_length=3000)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["customer_number", "sending_date"],
                name="pkem"
            )
        ]

        # managed = False
        # db_table = 'A confirmar'
