from django.contrib import messages
from datetime import datetime
from django.utils import timezone
from decimal import Decimal
from django.http import HttpResponse
from django.db import transaction

from .forms import AdmissionForm, BookForm, MemberForm, BorrowForm, ReturnForm
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render
from webapp.models import Book, Member, BorrowRecord, Admission, Student, Employee, Customer, Account, Transaction, Loan, LoanTransaction

# Create your views here.
def index(request):
    return render(request, 'webapp/index.html')

def loginForm(request):
    return render(request, 'webapp/loginForm.html')

def processLogin(request):
    email = request.POST.get('email')
    password = request.POST.get('pswd')

    #Store in the session
    request.session['email'] = email
    request.session['password'] = password
    return redirect("homepage")

#Course Assignment

def course(request):
    return render(request, 'webapp/course.html')

def mode(request):
    return render(request, 'webapp/mode.html')

def schedule(request):
    return render(request,'webapp/schedule.html')

# def confirmation(request):
#     return render(request, 'webapp/confirmation.html')

def select_course(request):
    course = request.POST.get('course')

    request.session['course'] = course
    return redirect("modepage")

def select_mode(request):
    mode = request.POST.get('mode')

    request.session['mode'] = mode
    return redirect("schedulepage")

def select_schedule(request):
    schedule = request.POST.get('schedule')

    request.session['schedule'] = schedule
    return redirect("confirmationpage")

def show_confirmation(request):
    data = {
        'course' : request.session.get("course"),
        'mode' : request.session.get("mode"),
        'schedule': request.session.get("schedule")
    }
    return render(request, 'webapp/confirmation.html', {'data': data})

def home(request):
    # return render(request, 'webapp/home.html')
    email = request.session.get('email')
    # password = request.session.get('password')
    return render(request, "webapp/home.html", {"email" : email})

def about(request):
    # return render(request, 'webapp/about.html')
    email = request.session.get('email')
    # password = request.session.get('password')
    return render(request, "webapp/about.html", {"email" : email})

def contact(request):
    # return render(request, 'webapp/contact.html')
    email = request.session.get('email')
    # password = request.session.get('password')
    return render(request, "webapp/contact.html", {"email" : email})

def contacts(request):
    email = "medhasunkad13@gmail.com"
    return HttpResponse(f"Contact me at: {email}")

def personInfo(request):
    #Load the empty html form
    return render(request, 'webapp/personInfo.html')

def employeeInfo(request):
    return render(request, 'webapp/employeeInfo.html')

def processPersonInfo(request):
    username = request.POST.get("name")
    useremail = request.POST.get("email")
    userNumber = request.POST.get("number")
    return HttpResponse(f"Name: {username} Email: {useremail} PhoneNo.: {userNumber}")

def processEmpInfo(request):
    empId = request.POST.get("id")
    empName = request.POST.get("name")
    empSal = float(request.POST.get("sal"))
    Bonus = empSal * 0.15
    netSal = empSal + Bonus
    return HttpResponse(f"EmpId: {empId} EmpName: {empName} EmpSal: {empSal} Bonus: {Bonus} NetSal: {netSal} ")

def userInfo(request):
    name = "Medha Sunkad"
    email = "medhasunkad@gmail.com"
    phNo = "7411327826"
    return render(request, 'webapp/userInfo.html', {'name': name, 'email': email, 'phNo': phNo})

def update_admission(request, r):
    adms = Admission.objects.get(regNo=r)

    if request.method == "POST":
        form = AdmissionForm(request.POST, adms)

def studentResult(request):
    students = [ 
    {'regNo' : "654132", 'name' : "Jane Smith", 'percentage' : 85.5},
    {'regNo' : "789012", 'name' : "Bob Doe", 'percentage' : 92.3}, 
    {'regNo' : "345678", 'name' : "Alice Johnson", 'percentage' : 78.9}
    ]
    context = {'students': students} #context is a dictionary which has key as 'students' and value as the list of students.
    #list has to be passed as a dictionary to the template, so we are using context as a key and list as value.
    return render(request, 'webapp/studentResult.html', {'context': context})

def empInfo(request):
    emp = [
        {'empID': "E001", 'name': "Kavya Verma", 'department': "HR", 'salary': 50000},
        {'empID': "E002", 'name': "Arjun Mittal", 'department': "Finance", 'salary': 60000},
        {'empID': "E003", 'name': "Richa Ghosh", 'department': "IT", 'salary': 70000}
    ]
    context = {'emp': emp}
    return render(request, 'webapp/empInfo.html', {'context': context})

def studentReg(request):
    return render(request, 'webapp/studentRegForm.html')

def studentSuccess(request):
    # return render(request, 'webapp/studentSuccess.html')
    data = {
        "name": request.POST.get("name"),
        "email": request.POST.get("email"),
        "gender": request.POST.get("gender"),
        "branch": request.POST.get("branch"),
        "hostel": request.POST.get("hostel")
    }
    return render(request, 'webapp/studentSuccess.html', {'studentRegForm': data})

def calculate(request):
    result = None

    if request.method == "POST":
        num1 = int(request.POST.get("num1"))
        num2 = int(request.POST.get("num2"))
        result = num1 + num2

    return render(request, 'webapp/addForm.html', {'result': result})

def createCookie(request):
    #Create a cookie and send it as response to the browser
    response = HttpResponse("Cookie has been set")
    response.set_cookie('username', 'Alice', max_age=60)
    return response

def fetchCookie(request):
    #Read cookie value coming from the request object(browser) and send it as response
    username = request.COOKIES.get('username')
    return HttpResponse(f"Username from cookie: {username}")

def productInfo(request):
    productlist = [
        {'name': "Laptop", 'price': 40000, 'description': "A high-performance laptop suitable for gaming and work."},
        {'name': "Smartphone", 'price': 20000, 'description': "A sleek smartphone with a powerful camera and long battery life."},
        {'name': "Headphones", 'price': 5000, 'description': "Noise-cancelling headphones with excellent sound quality."}
    ]
    return render(request, 'webapp/productInfo.html', {'products': productlist})

def productDetails(request, name, price):
    return HttpResponse(f"Details of Product: Name: {name} Price: {price}")

def register(request):
    if request.method == "POST":
        sname = request.POST.get("name")
        scourse = request.POST.get("course")
        semail = request.POST.get("email")
        sphone = request.POST.get("phone")

        #Save to database
        try:
            Student.objects.create(name=sname, course = scourse, email = semail, phone = sphone)
            return HttpResponse(f"User {sname} registered successfully!")
        except Exception as e:
            return HttpResponse(f"Error occurred while registering user: {e}")
    return render(request, "webapp/regForm.html")

def getStudents(request):
    students = Student.objects.all()
    return render(request, "webapp/viewStudents.html", {"students": students})

def getStudentDetails(request, regNo, name, course, email, phone):
    return HttpResponse(
        f"Student Details: RegNo: {regNo} Name: {name} Course: {course} Email: {email} Phone: {phone}"
    )

def editStudent(request, regNo):
    #Search row to be edited and load it in the editForm.html
    try:
        student = Student.objects.get(regNo = regNo)
        return render(request, "webapp/editForm.html", {'student' : student})
    except Student.DoesNotExist:
        return HttpResponse(f"Student with RegNo {regNo} does not exist.")
    
def updateStudent(request):
    regNo = request.POST.get("regNo")
    name = request.POST.get("name")
    email = request.POST.get("email")
    phone = request.POST.get("phone")

    #Fetch the record to be updated
    student = Student.objects.get(regNo=regNo)

    #Update the table with new data
    student.name = name
    student.email = email
    student.phone = phone
    student.save()
    return redirect("getStudents")

def searchStudent(request):

    students = None
    query = None

    if request.method == "GET":
        query = request.GET.get("query")

        if query:
            students = Student.objects.filter(name=query)

    return render(request, "webapp/search.html", {
        "students": students,
        "query": query
    })

def deleteStudent(request, regNo):
    try:
        student = Student.objects.get(regNo=regNo)
        student.delete()
        return HttpResponse(f"Student with RegNo {regNo} deleted successfully!")
    except Student.DoesNotExist:
        return HttpResponse(f"Student with RegNo {regNo} does not exist.")
    
def registerEmp(request):
    if request.method == 'POST':
        ename = request.POST.get("name")
        egender = request.POST.get("gender")
        edept = request.POST.get("department")
        esal = request.POST.get("salary")
        ephone = request.POST.get("phoneNo")

    #Save to database
        try:
            Employee.objects.create(name=ename, gender=egender, department=edept, salary=esal, phoneNo = ephone)
            return HttpResponse(f"User {ename} registered successfully!")
        except Exception as e:
            return HttpResponse(f"Error occurred while registering user: {e}")
    return render(request, "webapp/empRegForm.html")

def getEmployees(request):
    employees = Employee.objects.all()
    return render(request, "webapp/viewEmployees.html", {'employees' : employees})

#Bank Application
def loginCheck(request):
    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('pswd')

        user = authenticate(request, username=username, password=password)

        print("USER: ", user)

        if user is not None:
            login(request, user)

            if user.is_staff:
                return redirect('adminHomePage')
            else:
                return render(request, 'webapp/Login.html', {
                    'error': 'Not authorized'
                })

        else:
            return render(request, 'webapp/Login.html', {
                'error': 'Invalid credentials'
            })

    return render(request, 'webapp/Login.html')

def adminHome(request):
    #fetch session data and display it in the home page
    
    return render(request,"webapp/adminHome.html")

def saveCustomer(request):
    if request.method == "POST":
        cname = request.POST.get("fullName")
        cemail = request.POST.get("email")
        ccity = request.POST.get("city")
        ccountry = request.POST.get("country")
        cphone = request.POST.get("phone")

        try:
            Customer.objects.create(
                fullName=cname,
                email=cemail,
                city=ccity,
                country=ccountry,
                phone=cphone
            )
            messages.success(request, f"Customer {cname} created successfully!")
            return redirect("getCustomers")

        except Exception as e:
            messages.error(f"Error occurred while creating customer: {e}")

    return render(request, "webapp/customer.html")

def getCustomers(request):
    customers = Customer.objects.all()
    return render(request, "webapp/viewCustomers.html", {'customers' : customers})

def saveAccount(request):
    if request.method == "POST":
        _cid = request.POST.get("cust_no")
        _accType = request.POST.get("accType")
        # _bal = Decimal(request.POST.get("balance"))
        # _status = request.POST.get("status")

        try:
            #cust_id is from models.py and _cid from this function
            customer = Customer.objects.get(cust_id=_cid)

            Account.objects.create(
                    customer=customer,
                    accType=_accType,
                    # balance=_bal,
                    # status=_status
            )
            messages.success(request, f"Account with {_cid} created successfully!")
            return redirect("getAccount")
        except Exception as e:
            messages.error(f"Error occurred while creating customer: {e}")

    customers = Customer.objects.all()
    return render(request, "webapp/account.html", {'customers' : customers})

def getAccount(request):
    accounts = Account.objects.all()
    return render(request, "webapp/viewAccount.html", {'accounts' : accounts})

def saveTransactions(request):

    if request.method == "POST":
        try:
            credit = Decimal(request.POST.get("credit"))
            mode = request.POST.get("mode")
            acc_no = request.POST.get("acc_no")

            with transaction.atomic():
                account = Account.objects.get(acc_Id=acc_no)

                if account.status != "ACTIVE":
                    raise Exception("Account is Closed")

                current_bal = account.balance
                new_bal = current_bal + credit

                account.balance = new_bal
                account.save()

                # raise Exception("Testing rollback")

                Transaction.objects.create(
                    acc_no=account,
                    credit=credit,
                    transaction_mode=mode,
                    balance=new_bal
                )

            messages.success(request, "Transaction saved successfully!")
            return redirect("getTransactions")

        except Exception as e:
            messages.error(request, str(e))

    accounts = Account.objects.all()
    return render(request, "webapp/transaction.html", {"accounts": accounts})

def withdrawMoney(request):
    if request.method == "POST":
        try:
            _debit = Decimal(request.POST.get("debit"))
            # _mode = request.POST.get("mode")
            acc_no = request.POST.get("acc_no")

            with transaction.atomic():
                account = Account.objects.get(acc_Id=acc_no)

                current_bal = account.balance

                if current_bal < _debit:
                    raise Exception("Insufficient Balance")
                elif(account.status != 'ACTIVE'):
                    raise Exception("Account is closed!")

                newBal = current_bal - _debit
                account.balance = newBal

                if newBal == 0:
                    account.status = "CLOSED"

                account.save()

                Transaction.objects.create(
                    acc_no=account,
                    debit=_debit,
                    transaction_mode="CHEQUE",
                    balance=newBal
                )

            messages.success(request, "Money withdrawal successful!")
            return redirect("getTransactions")

        except Exception as e:
            messages.error(request, str(e))

    accounts = Account.objects.all()
    return render(request, "webapp/withdraw.html", {"accounts": accounts})

def getTransactions(request):
    transactions = Transaction.objects.all()
    return render(request, "webapp/viewTransactions.html", {'transactions' : transactions})

import datetime
def applyLoan(request):

    if request.method == "POST":

        cust_ID = request.POST.get("customer_id")
        loan_amt = Decimal(request.POST.get("loanAmt"))
        intR = Decimal(request.POST.get("int_rate"))
        duration = int(request.POST.get("duration"))                                                                                  
        # loanStatus = request.POST.get("status")

        try:
            if(intR < 1 or intR > 5):
                messages.error(request, "Interest rate must be between 1 to 5")
                return redirect("applyLoan")
            
            interest = (loan_amt * intR * duration) / Decimal(100)
            total_payable = loan_amt + interest

            today = datetime.date.today()
                                                                                       
            new_month = today.month - 1 + duration
            new_year = today.year + new_month // 12
            new_month = new_month % 12 + 1

            loan_repay_date = datetime.date(new_year, new_month, today.day)
                #cust_id from customer model and cust_ID from this function
            customer = Customer.objects.get(cust_id=cust_ID)

            Loan.objects.create(
                custID=customer,
                loanAmt=loan_amt,
                int_rate=intR,
                # loan_date=today.date(),
                loan_repay_date=loan_repay_date,
                loan_payable=total_payable,
                loan_bal=total_payable,
                # loan_status=loanStatus
            )

            messages.success(request, "Loan application submitted successfully!")
            return redirect("getLoans")

        except Exception as e:
            messages.error(request, f"Error occurred while applying for loan: {e}")
            return redirect("getLoans")

    cust = Customer.objects.all()
    return render(request, "webapp/loan.html", {"cust": cust})

def getLoans(request):
    loans = Loan.objects.all()
    return render(request, "webapp/viewLoans.html", {'loans' : loans})

def repayLoan(request):
    if request.method == "POST":
        loanAccNo = request.POST.get("loan_acc_no")
        repaying_amt = Decimal(request.POST.get("repay"))
        mode = request.POST.get("mode")
        try:
            #loan_acc_no from Loan Model and loanAccNo from this method
            loan_holder = Loan.objects.get(loan_acc_no=loanAccNo)
            if(repaying_amt > loan_holder.loan_bal) :
                messages.error(request, "Repayment amount exceeds outstanding loan balance.")
            else:
                newBalance = loan_holder.loan_bal - repaying_amt

                LoanTransaction.objects.create(
                    loanAcc_No = loan_holder,
                    Credit = repaying_amt,
                    bal = newBalance,
                    payment_mode = mode
                )
                #update loan table
                loan_holder.loan_bal = newBalance
                loan_holder.save()
                if(loan_holder.loan_bal == 0):
                    loan_holder.loan_status = "Closed"
                    loan_holder.save()
                    messages.success(request, "Loan repaid successfully! Loan Account Closed!")
                else:
                    remaining = loan_holder.loan_payable - repaying_amt
                    messages.error(request, f"Loan amount paid: {repaying_amt}. Remaining amount to be paid: {remaining}")
        except Exception as e:
            messages.error(request, f"Error occurred while processing loan repayment: {e}")
    loans = Loan.objects.all()
    return render(request, "webapp/loanTransaction.html", {"loans": loans})

def getLoanTransactions(request):
    loan_transactions = LoanTransaction.objects.all()
    return render(request, "webapp/viewLoanTransactions.html", {'loan_transactions' : loan_transactions})

def searchCustomer(request):

    customers = None
    query = None

    if request.method == "GET" and "query" in request.GET:
        query = request.GET.get("query")
        customers = Customer.objects.filter(cust_id=query)

        if not customers:
          messages.error(request, f"No customer with id {query}")

    return render(request, "webapp/searchCustomer.html", {
        "customers": customers,
        "query": query
    })

def searchAccount(request):
    accounts = None
    query = None

    if request.method == "GET" and "query" in request.GET:
        query = request.GET.get("query")
        accounts = Account.objects.filter(acc_Id=query)

        if not accounts:
            messages.error(request, f"No account with id {query}")

    return render(request, "webapp/searchAccount.html", {
        "accounts": accounts,
        "query": query
    })

def closeAccount(request, acc_no):
    try:
        accounts = Account.objects.get(acc_Id = acc_no)
        return render(request, "webapp/confirmCloseAccount.html", {'accounts' : accounts})
    except Account.DoesNotExist:
        return HttpResponse(f"Account with id {acc_no} does not exist.")
    
def confirmClosing(request):
    acc_no = request.POST.get("acc_no")

    #Fetch the record to be updated
    accounts = Account.objects.get(acc_Id = acc_no)

    accounts.balance = 0.00
    accounts.status = "CLOSED"
    accounts.save()

    return redirect("getAccount")
    
def searchLoanAccount(request):
    lAccounts = None
    query = None

    if request.method == "GET" and "query" in request.GET:
        query = request.GET.get("query")
        lAccounts = Loan.objects.filter(loan_acc_no=query)

        if not lAccounts:
            messages.error(request, f"No loan account with id {query}")

    return render(request, "webapp/searchLoanAccount.html", {
        "lAccounts": lAccounts,
        "query": query
    })

import datetime
def last10DaysTransaction(request):
    customerDetails = None
    query = None

    if request.method == "GET" and "query" in request.GET:
        query = request.GET.get("query")

        accounts = Account.objects.filter(acc_Id=query)

        if not accounts:
            messages.error(request, f"No account with id {query}")
            return render(request, 'webapp/last10Days.html', {
                'customerDetails': None,
                'query': query
            })

        account = accounts.first()

        today = datetime.date.today()
        last_10_days = today - datetime.timedelta(days=10)

        customerDetails = Transaction.objects.filter(
            acc_no=account,
            transaction_date__gte=last_10_days
        ).order_by('-transaction_date')

    return render(request, 'webapp/last10Days.html', {
        'customerDetails': customerDetails,
        'query': query
    })

def last30DaysTransaction(request):
    customerDetails = None
    query = None

    if request.method == "GET" and "query" in request.GET:
        query = request.GET.get("query")

        accounts = Account.objects.filter(acc_Id=query)

        if not accounts:
            messages.error(request, f"No account with id {query}")
            return render(request, 'webapp/last10Days.html', {
                'customerDetails': None,
                'query': query
            })

        account = accounts.first()

        today = datetime.date.today()
        last_30_days = today - datetime.timedelta(days=30)

        customerDetails = Transaction.objects.filter(
            acc_no=account,
            transaction_date__gte=last_30_days
        ).order_by('-transaction_date')

    return render(request, 'webapp/last30Days.html', {
        'customerDetails': customerDetails,
        'query': query
    })

# def transfer(sender, amount):
#     with transaction.atomic():
#         sender.balance -= amount
#         sender.save()

# def withdraw(receiver, amount):
#     with transaction.atomic():
#         receiver.balance += amount
#         receiver.save()

#Admission
def add_admission(request):
    if request.method == "POST":
        #get the form object filled with the data
        form = AdmissionForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            print(request.FILES)
            return redirect("viewAdmission")
    else:
        form = AdmissionForm()
    return render(request, 'webapp/AdmissionForm.html', {"form" : form})
    
def viewAdmission(request):
    admissions = Admission.objects.all()
    return render(request, 'webapp/viewAdmissions.html', {'admissions' : admissions})

#Library Management System
def bookDetails(request):
    if request.method == "POST":
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("addMember")
    else:
        form = BookForm()

    return render(request, 'webapp/bookForm.html', {"form": form})
        
def add_member(request):
    if request.method == "POST":
        #get the form object filled with the data
        form = MemberForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("borrowBook")
    else:
        form = MemberForm()
    return render(request, 'webapp/memberForm.html', {"form" : form})
        
def borrow_book(request):
    if request.method == "POST":
        form = BorrowForm(request.POST)

        if form.is_valid():
            record = form.save()

            book = record.book
            book.isAvailable = False
            book.save()
            # print(book.isAvailable)

            return redirect("ReturnCode")
    else:
        form = BorrowForm()

    return render(request, 'webapp/borrowForm.html', {"form": form})

def ReturnCode(request):
    if request.method == "POST":
        form = ReturnForm(request.POST)

        if form.is_valid():
            record = form.cleaned_data['borrowcode']

            record.return_date = timezone.now()
            record.save()

            record.book.isAvailable = True
            record.book.save()

            return redirect("viewBorrowRecords")
    else:
        form = ReturnForm()

    return render(request, 'webapp/returnForm.html', {"form": form})

def viewBook(request):
    books = Book.objects.all()
    return render(request, 'webapp/viewBooks.html', {"books" : books})

def viewMember(request):
    members = Member.objects.all()
    return render(request, "webapp/viewMember.html", {'members': members})

def viewBorrowRecords(request):
    borrow_records = BorrowRecord.objects.all()
    return render(request, "webapp/viewBorrowRecords.html", {'borrow_records' : borrow_records})