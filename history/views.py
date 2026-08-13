from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect
import csv
import json

from .models import Customer
from .models import Agreement
from .models import Invoice
from .models import CCTransaction
from .models import CCEvent
from .models import List
from .models import Email


def index(request, client_id=None):
    # First checks if the app search was used.
    client_search = request.GET.get("id")

    if client_search == "":
        return redirect('index')

    if client_search:
        client_search = client_search.strip()
        search_type = request.GET.get("searchtype")

        if search_type == "2":
            try:
                client_search = str(Customer.objects.get(email_address__iexact=client_search).customer_number)
            except Customer.DoesNotExist:
                return redirect('index', client_id=client_search)
            except Customer.MultipleObjectsReturned:
                email_search = Customer.objects.filter(email_address__iexact=client_search).values_list(
                                                                                        'customer_number', flat=True)

                plural = False

                for repeat in email_search:
                    if plural:
                        client_search = client_search + '&' + str(repeat)
                    else:
                        client_search = str(repeat)
                        plural = True

        return redirect('index', client_id=client_search)

    # --------------------------------------------------------------

    # Will always works with the Customer Number.
    context = {
        "customers": [], "agreements": [], "invoices": [],
        "cctransactions": [], "ccevents": [], "lists": [],
        "emails": [], "client": []}

    if client_id:
        # Transforms the Client Id information into a list for the filters.
        client_list = [int(c_id) for c_id in client_id.split('&') if c_id.isdigit()]
        customers = Customer.objects.filter(customer_number__in=client_list)

        if customers:
            agreements = Agreement.objects.filter(customer_number__in=client_list)
            invoices = Invoice.objects.filter(customer_number__in=client_list)
            cctransactions = CCTransaction.objects.filter(customer_number__in=client_list)
            ccevents = CCEvent.objects.filter(customer_number__in=client_list)
            lists = List.objects.filter(customer_number__in=client_list)

            # --------------------------------------------------------------

            # emails_raw = Email.objects.filter(customer_number__in=client_list)
            #
            # emails = []
            #
            # if emails_raw:
            #     for email in emails_raw:
            #         # If field is string.
            #         if isinstance(email.extended_attributes, str):
            #             # Try to convert text in a dictionary.
            #             try:
            #                 # According to seen format in the field, we replace "\," por ",".
            #                 clean_json = email.extended_attributes.replace("\,", ",")
            #                 attributes = json.loads(clean_json)
            #             except:
            #                 attributes = {}
            #         # If field is Json.
            #         elif isinstance(email.extended_attributes, dict):
            #             attributes = emails.extended_attributes
            #
            #         email.subject = attributes.get("email_subject", "Sin asunto")
            #         email.sender_email = attributes.get("from_address", "Desconocido")
            #         email.sender_name = attributes.get("from_name", "Desconocido")
            #         email.preheader_text = attributes.get("preheader_text", "")
            #         email.template = attributes.get("template", "N/A")
            #         email.reason = attributes.get("reason", "")
            #         email.trigger_name = attributes.get("trigger_name", "N/A")
            #         email.utm_campaign = attributes.get("utm_campaign", "N/A")
            #         email.utm_medium = attributes.get("utm_medium", "N/A")
            #         email.utm_source = attributes.get("utm_source", "N/A")
            #
            #         emails.append(email)

            context.update({"customers": customers, "agreements": agreements, "invoices": invoices,
                            "cctransactions": cctransactions, "ccevents": ccevents, "lists": lists, # "emails": emails,
                            "client": client_list})

    return render(request, "index.html", context)


def export_csv(request):

    client = request.GET.get("id")
    client_list = [int(c_id) for c_id in client.split('_') if c_id.isdigit()]

    table = request.GET.get("table")

    response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
    response['Content-Disposition'] = f'attachment; filename="{table}_{client}.csv"'

    writer = csv.writer(response)

    match table:
        case "Agreements":
            # Writing the first line.
            writer.writerow(['order_id', 'customer_number', 'agreement_id', 'agreement_term', 'item_number', 'add_date',
                             'version_start_date', 'term_expiration_date', 'term_period', 'agr_id_expiration_date',
                             'billing_status_desc', 'renewal_flag', 'unit_price', 'installment_billing_code',
                             'billing_currency', 'renewal_price', 'renewal_inst_billing_code', 'renewal_number_inst',
                             'renewal_price_per_inst', 'renewal_service_period', 'agreement_status_desc',
                             'agreement_type', 'agreement_type_desc', 'promocode', 'promo_choice', 'order_number',
                             'electronic_payment_id'])

            # Get the data and write it on the file.
            agreements = Agreement.objects.filter(customer_number__in=client_list)

            for row in agreements:
                writer.writerow([row.order_id, row.customer_number, row.agreement_id, row.agreement_term,
                                 row.item_number, row.add_date, row.version_start_date, row.term_expiration_date,
                                 row.term_period, row.agr_id_expiration_date, row.billing_status_desc, row.renewal_flag,
                                 row.unit_price, row.installment_billing_code, row.billing_currency, row.renewal_price,
                                 row.renewal_inst_billing_code, row.renewal_number_inst, row.renewal_price_per_inst,
                                 row.renewal_service_period, row.agreement_status_desc, row.agreement_type,
                                 row.agreement_type_desc, row.promocode, row.promo_choice, row.order_number,
                                 row.electronic_payment_id])

        case "Invoices":
            # Writing the first line.
            writer.writerow(['order_id', 'customer_number', 'agreement_id', 'agreement_term', 'doc_id', 'apply_to_order',
                             'control_group_date', 'sequence', 'due_date', 'credit_debit', 'credit_debit_desc',
                             'payment_type_desc', 'payment_code', 'electronic_payment_id', 'debit_paid', 'total_debit',
                             'total_paid', 'reverse_amount', 'credit_document_num', 'credit_type', 'credit_type_desc',
                             'posted', 'credit_amount', 'installment_billing_code', 'number_installments', 'currency',
                             'office_number', 'credit_voucher', 'order_number'])

            # Get the data and write it on the file.
            invoices = Invoice.objects.filter(customer_number__in=client_list)

            for row in invoices:
                writer.writerow([row.order_id, row.customer_number, row.agreement_id, row.agreement_term, row.doc_id,
                                 row.apply_to_order, row.control_group_date, row.sequence, row.due_date,
                                 row.credit_debit, row.credit_debit_desc, row.payment_type_desc, row.payment_code,
                                 row.electronic_payment_id, row.debit_paid, row.total_debit, row.total_paid,
                                 row.reverse_amount, row.credit_document_num, row.credit_type, row.credit_type_desc,
                                 row.posted, row.credit_amount, row.installment_billing_code, row.number_installments,
                                 row.currency, row.office_number, row.credit_voucher, row.order_number])

        case "CCTransactions":
            # Writing the first line.
            writer.writerow(['cc_transaction_number', 'customer_number', 'transaction_add_date', 'transaction_type',
                             'transaction_status', 'transaction_status_desc', 'amount', 'last_date',
                             'electronic_payment_id', 'office_number', 'currency', 'payment_code', 'payment_type',
                             'number_attempts', 'cc_id', 'merchant_number', 'processor', 'cc_activity_id', 'file_id',
                             'order_number'])

            # Get the data and write it on the file.
            cctransactions = CCTransaction.objects.filter(customer_number__in=client_list)

            for row in cctransactions:
                writer.writerow([row.cc_transaction_number, row.customer_number, row.transaction_add_date,
                                 row.transaction_type, row.transaction_status, row.transaction_status_desc, row.amount,
                                 row.last_date, row.electronic_payment_id, row.office_number, row.currency,
                                 row.payment_code, row.payment_type, row.number_attempts, row.cc_id, row.merchant_number,
                                 row.processor, row.cc_activity_id, row.file_id, row.order_number])

        case "CCEvents":
            # Writing the first line.
            writer.writerow(['cc_transaction_number', 'customer_number', 'cc_id', 'transaction_status', 'cc_activity_id',
                             'event_status', 'event_creation_date', 'event_processed_date', 'cc_response_code',
                             'cc_bank_response_code', 'vendor_reference', 'update_date', 'authorization_code'])

            # Get the data and write it on the file.
            ccevents = CCEvent.objects.filter(customer_number__in=client_list)

            for row in ccevents:
                writer.writerow([row.cc_transaction_number, row.customer_number, row.cc_id, row.transaction_status,
                                 row.cc_activity_id, row.event_status, row.event_creation_date, row.event_processed_date,
                                 row.cc_response_code, row.cc_bank_response_code, row.vendor_reference, row.update_date,
                                 row.authorization_code])

        case "Lists":
            # Writing the first line.
            writer.writerow(['customer_number', 'email_id', 'email_address', 'list_code', 'list_desc', 'email_status',
                             'email_status_desc', 'list_source', 'list_original_source', 'owning_org', 'date_add'])

            # Get the data and write it on the file.
            lists = List.objects.filter(customer_number__in=client_list)

            for row in lists:
                writer.writerow([row.customer_number, row.email_id, row.email_address, row.list_code, row.list_desc,
                                 row.email_status, row.email_status_desc, row.list_source, row.list_original_source,
                                 row.owning_org, row.date_add])

        # case "Emails":
        #     # Writing the first line.
        #     writer.writerow(['customer_number', 'email', 'action', 'sending_date', 'subject', 'sender_email',
        #                      'sender_name', 'preheader_text', 'template', 'reason', 'trigger_name', 'utm_campaign',
        #                      'utm_medium', 'utm_source'])
        #
        #     # --------------------------------------------------------------
        #     # Get the data and write it on the file.
        #     emails_raw = Email.objects.filter(customer_number__in=client_list)
        #
        #     emails = []
        #
        #     if emails_raw:
        #         for email in emails_raw:
        #             # If field is string.
        #             if isinstance(email.extended_attributes, str):
        #                 # Try to convert text in a dictionary.
        #                 try:
        #                     # According to seen format in the field, we replace "\," por ",".
        #                     clean_json = email.extended_attributes.replace("\,", ",")
        #                     attributes = json.loads(clean_json)
        #                 except:
        #                     attributes = {}
        #             # If field is Json.
        #             elif isinstance(email.extended_attributes, dict):
        #                 attributes = emails.extended_attributes
        #
        #             email.subject = attributes.get("email_subject", "Sin asunto")
        #             email.sender_email = attributes.get("from_address", "Desconocido")
        #             email.sender_name = attributes.get("from_name", "Desconocido")
        #             email.preheader_text = attributes.get("preheader_text", "")
        #             email.template = attributes.get("template", "N/A")
        #             email.reason = attributes.get("reason", "")
        #             email.trigger_name = attributes.get("trigger_name", "N/A")
        #             email.utm_campaign = attributes.get("utm_campaign", "N/A")
        #             email.utm_medium = attributes.get("utm_medium", "N/A")
        #             email.utm_source = attributes.get("utm_source", "N/A")
        #
        #             emails.append(email)
        #         # --------------------------------------------------------------
        #
        #     for row in emails:
        #         writer.writerow([row.customer_number, row.email, row.action, row.sending_date, row.subject,
        #                          row.sender_email, row.sender_name, row.preheader_text, row.template, row.reason,
        #                          row.trigger_name, row.utm_campaign, row.utm_medium, row.utm_source])

    return response
# Create your views here.
