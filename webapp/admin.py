from django.contrib import admin
from django.utils.html import format_html
from .models import Admission, Student, Employee, Customer, Account, Transaction, Loan, LoanTransaction, Book, Member, BorrowRecord

class StudentAdmin(admin.ModelAdmin):
    list_display = ("regNo", "name", "course", "email", "phone")
    list_filter = ("course", "name",)
    search_fields = ("name", "regNo")

admin.site.register(Student, StudentAdmin)

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("empId", "name", "gender", "department", "salary", "phoneNo")
    list_filter = ("gender", "department")
    search_fields = ("empId", "name",)

admin.site.register(Employee, EmployeeAdmin)

class CustomerAdmin(admin.ModelAdmin):
    list_display = ("cust_id", "fullName", "email", "city", "country", "phone", "date")

admin.site.register(Customer, CustomerAdmin)

class AccountAdmin(admin.ModelAdmin):
    list_display = ("acc_Id", "customer", "accType", "balance", "date_opened", "status")

admin.site.register(Account, AccountAdmin)

class TransactionAdmin(admin.ModelAdmin):
    list_display = ("transaction_id", "acc_no", "debit", "credit", "transaction_date", "transaction_mode", "balance")

admin.site.register(Transaction, TransactionAdmin)

class LoanAdmin(admin.ModelAdmin):
    list_display = ("loan_acc_no", "custID", "loanAmt", "int_rate", "loan_date", "loan_repay_date", "loan_payable", "loan_bal", "loan_status")

admin.site.register(Loan, LoanAdmin)

class LoanTransactionAdmin(admin.ModelAdmin):
    list_display = ("transactionID", "loanAcc_No", "Credit", "transactionDate", "payment_mode", "bal")

admin.site.register(LoanTransaction,LoanTransactionAdmin)

class AdmissionAdmin(admin.ModelAdmin):
    list_display = ("regNo", "name", "course", "email", "gender", "phone", "photo_tag_display")

    def photo_tag_display(self, obj):
        if obj.photo_tag:
            return format_html('<img src="{}" width="50" height="50" />', obj.photo_tag.url)
        return "No Photo"
    
    photo_tag_display.short_description = 'Photo'

admin.site.register(Admission, AdmissionAdmin)

class BookAdmin(admin.ModelAdmin):
    list_display = ("bookCode", "title", "author", "isAvailable")

admin.site.register(Book, BookAdmin)

class MemberAdmin(admin.ModelAdmin):
    list_display = ("memberCode", "name", "gender", "email", "membership_date")

admin.site.register(Member, MemberAdmin)

class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ("borrowcode", "book", "member", "borrow_date", "return_date")

admin.site.register(BorrowRecord, BorrowRecordAdmin)