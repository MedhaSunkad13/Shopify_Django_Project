from django.db import models
from django.core.validators import RegexValidator

# Create your models here.
class Student(models.Model):
    COURSE_CHOICES = [
        ('BCA', 'BCA'),
        ('MCA', 'MCA'),
        ('BBA', 'BBA'),
        ('MBA', 'MBA'),
    ]
    name_validator = RegexValidator(
        regex=r'^[A-Za-z ]+$',
        message="Name should contain only letters and spaces"
    )
    phone_validator = RegexValidator(
        regex=r'^\d+$',
        message="Phone number should contain only digits"
    )
    regNo = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, validators=[name_validator])
    course = models.CharField(max_length=50, choices=COURSE_CHOICES)
    email = models.EmailField(max_length=30)
    phone = models.CharField(max_length=10, validators=[phone_validator])

    def __str__(self):
        return f"{self.regNo} {self.name} {self.course} {self.email} {self.phone}"

class Employee(models.Model):
    DEPT_CHOICES = [
        ("IT", "IT"),
        ("HR", "HR"),
        ("SALES", "SALES"),
        ("FINANCE", "FINANCE")
    ]
    name_validator = RegexValidator(
        regex=r'^[A-Za-z ]+$',
        message="Name should contain only letters and spaces"
    )
    phone_validator = RegexValidator(
        regex=r'^\d+$',
        message="Phone number should contain only digits"
    )
    empId = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, validators=[name_validator])
    gender = models.CharField(max_length=10)
    department = models.CharField(max_length=50, choices=DEPT_CHOICES)
    salary = models.FloatField(max_length=30)
    phoneNo = models.CharField(max_length=10, validators=[phone_validator])

class Admission(models.Model):
    COURSE_CHOICES = [
        ('', '--Choose your course--'),
        ('AI', 'AI'),
        ('ML', 'ML'),
        ('Data Analytics', 'Data Analytics'),
        ('Python Django', 'Python Django'),
        ('MERN Stack', 'MERN Stack'),
    ]

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female')
    ]

    name_validator = RegexValidator(
        regex=r'^[A-Za-z ]+$',
        message="Name should contain only letters and spaces"
    )
    phone_validator = RegexValidator(
        regex=r'^\d+$',
        message="Phone number should contain only digits"
    )
    regNo = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, validators=[name_validator])
    course = models.CharField(max_length=50, choices=COURSE_CHOICES)
    email = models.EmailField(max_length=30)
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES, blank=False)
    phone = models.CharField(max_length=10, validators=[phone_validator])
    photo_tag = models.ImageField(upload_to='Photos/', null=True, blank=True)

    def __str__(self):
        return f"{self.regNo} {self.name} {self.course} {self.gender} {self.email} {self.phone}"

#------------------------------------------------------------------#

class Admin(models.Model):
    username = models.CharField(max_length=10, primary_key=True)
    password = models.CharField(max_length=20)

class Customer(models.Model):

    name_validator = RegexValidator(
        regex=r'^[A-Za-z ]+$',
        message="Name should contain only letters and spaces"
    )

    phone_validator = RegexValidator(
        regex=r'^\d+$',
        message="Phone number should contain only digits"
    )

    cust_id = models.AutoField(primary_key=True)
    fullName = models.CharField(max_length=50, validators=[name_validator])
    email = models.EmailField(max_length=30)
    city = models.CharField(max_length=20)
    country = models.CharField(max_length=20)
    phone = models.CharField(max_length=10, validators=[phone_validator])
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.cust_id} {self.fullName} {self.email}"


class Account(models.Model):

    ACC_TYPE = [
        ('SAVINGS', 'SAVINGS'),
        ('CURRENT', 'CURRENT')
    ]

    STATUS_TYPE = [
        ('ACTIVE', 'ACTIVE'),
        ('CLOSED', 'CLOSED')
    ]

    acc_Id = models.BigAutoField(primary_key=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="accounts")
    accType = models.CharField(max_length=7, choices=ACC_TYPE)
    balance = models.DecimalField(default=5000, decimal_places=2, max_digits=10)
    date_opened = models.DateTimeField(auto_now_add=True)
    status = models.CharField(default="ACTIVE", choices=STATUS_TYPE, max_length=10)

    def __str__(self):
        return f"{self.acc_Id} {self.customer} {self.accType}"
    
class Transaction(models.Model):
    transaction_id = models.AutoField(primary_key=True)
    acc_no = models.ForeignKey(Account, on_delete=models.CASCADE)
    debit = models.DecimalField(decimal_places=2, max_digits=12, default=0)
    credit = models.DecimalField(decimal_places=2, max_digits=12, default=0)
    transaction_date = models.DateTimeField(auto_now_add=True)
    transaction_mode = models.CharField(max_length=15)
    balance = models.DecimalField(decimal_places=2, max_digits=100) #After transaction

    def __str__(self):
        return f"{self.transaction_id} {self.acc_no} {self.transaction_mode} {self.balance}"

class Loan(models.Model):
    loan_acc_no = models.AutoField(primary_key=True)
    custID = models.ForeignKey(Customer, on_delete=models.CASCADE)
    loanAmt = models.PositiveIntegerField()
    int_rate = models.DecimalField(decimal_places=2, max_digits=100)
    loan_date = models.DateTimeField(auto_now_add=True)
    loan_repay_date = models.DateField()
    loan_payable = models.DecimalField(decimal_places=2, max_digits=100)
    loan_bal = models.DecimalField(decimal_places=2, max_digits=100)
    loan_status = models.CharField(max_length=20, default="Active")

    def __str__(self):
        return f"{self.loan_acc_no} {self.custID} {self.loanAmt} {self.int_rate} {self.loan_date}"
    
class LoanTransaction(models.Model):
    transactionID = models.AutoField(primary_key=True)
    loanAcc_No = models.ForeignKey(Loan, on_delete=models.CASCADE)
    Credit = models.DecimalField(decimal_places=2, max_digits=100)
    transactionDate = models.DateTimeField(auto_now_add=True)
    payment_mode = models.CharField(max_length=15)
    bal = models.DecimalField(decimal_places=2, max_digits=100)

    def __str__(self):
        return f"{self.transactionID} {self.loanAcc_No} {self.Credit}"
    
#Library Management
class Book(models.Model):
    CATEGORY_CHOICES = [
        ('', '--Choose Category--'),
        ('FIC', 'Fiction'),
        ('NF', 'Non-Fiction'),
        ('SCI', 'Science'),
        ('HIS', 'History'),
        ('BIO', 'Biography'),
    ]
     
    bookCode = models.AutoField(primary_key=True)
    title = models.CharField(max_length=30)
    author = models.CharField(max_length=30)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    isAvailable = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} - {self.author}"
    
class Member(models.Model):
    GENDER_CHOICES = [
        ('', "--Select Gender--"),
        ('Male', 'Male'),
        ('Female', 'Female')
    ]

    memberCode = models.AutoField(primary_key=True)
    name = models.CharField(max_length=20)
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES, blank=False)
    email = models.EmailField(max_length=30, unique=True)
    membership_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.membership_date}"

class BorrowRecord(models.Model):
    borrowcode = models.AutoField(primary_key=True)
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="borrow_records")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="borrow_records")
    borrow_date = models.DateField(auto_now_add=True)
    return_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.borrowcode} - {self.member.name} - {self.book.title}"