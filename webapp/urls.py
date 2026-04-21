from webapp import views
from django.urls import path

urlpatterns = [
    path('index/', views.index, name='index'),
    # path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),
    path('userInfo/', views.userInfo, name='userInfo'),

    path('studentResult/', views.studentResult, name='studentResult'),
    path('empInfo/', views.empInfo, name='empInfo'),

    path('personInfo/', views.personInfo, name='personInfo'),
    path('processPersonInfo/', views.processPersonInfo, name='processPersonInfo'),

    path('employeeInfo/', views.employeeInfo, name='employeeInfo'),
    path('processEmpInfo/', views.processEmpInfo, name='processEmpInfo'),

    path('home/', views.home, name='homepage'),
    path('about/', views.about, name='aboutpage'),
    path('contact/', views.contact, name='contactpage'),

    path('studentRegForm/', views.studentReg, name='studentRegForm'),
    path('studentSuccess/', views.studentSuccess, name='studentSuccess'),

    path('createCookie/', views.createCookie, name='createCookie'),
    path('fetchCookie/', views.fetchCookie, name='fetchCookie'),

    path('processLogin/', views.processLogin, name='processLogin'),
    path('loginForm/', views.loginForm, name='loginForm'),

    path('course/', views.course, name='coursepage'),
    path('select_course/', views.select_course, name='select_course'),

    path('mode/', views.mode, name='modepage'),
    path('select_mode/', views.select_mode, name='select_mode'),

    path('schedule/', views.schedule, name='schedulepage'),
    path('select_schedule/', views.select_schedule, name='select_schedule'),

    # path('confirmation/', views.confirmation, name='confirmationpage'),
    path('confirmation/', views.show_confirmation, name='confirmationpage'),
  
    path('calculate/', views.calculate, name='calculate'),

    path('productInfo/', views.productInfo, name='productInfo'),
    path('productDetails/<str:name>/<int:price>/', views.productDetails, name='productDetails'),

    path('register/', views.register, name='register'),
    path('getStudents/', views.getStudents, name='getStudents'),
    path('getStudentDetails/<int:regNo>/<str:name>/<str:course>/<str:email>/<str:phone>/', views.getStudentDetails, name='getStudentDetails'),
    path('deleteStudent/<int:regNo>/', views.deleteStudent, name='deleteStudent'),
    path('editStudent/<int:regNo>/', views.editStudent, name='editStudent'),
    path('updateStudent/', views.updateStudent, name="updateStudent"),
    path('searchStudent/', views.searchStudent, name="searchStudent"),
    path('addadmission/', views.add_admission, name="add_admission"),
    path('viewAdmission/', views.viewAdmission, name="viewAdmission"),

    path('registerEmp/', views.registerEmp, name='registerEmp'),
    path('getEmployees/', views.getEmployees, name='getEmployees'),

    #Bank Application
    path('login/', views.loginCheck, name='loginCheck'),
    path('adminHome/', views.adminHome, name='adminHomePage'),

    path('saveCustomer/', views.saveCustomer, name='saveCustomer'),
    path('getCustomers/', views.getCustomers, name='getCustomers'),
    path('searchCustomer/', views.searchCustomer, name='searchCustomer'),

    path('saveAccount/', views.saveAccount, name='saveAccount'),
    path('getAccount/', views.getAccount, name='getAccount'),
    path('searchAccount/', views.searchAccount, name='searchAccount'),
    path("closeAccount/<int:acc_no>/", views.closeAccount, name="closeAccount"),
    path("confirmClosing/", views.confirmClosing, name="confirmClosing"),

    path('saveTransactions/', views.saveTransactions, name='saveTransactions'),
    path('withdrawMoney/', views.withdrawMoney, name='withdrawMoney'),
    path('getTransactions/', views.getTransactions, name='getTransactions'),
    path('last10DaysTransaction/', views.last10DaysTransaction, name='last10DaysTransaction'),
    path('last30DaysTransaction/', views.last30DaysTransaction, name='last30DaysTransaction'),

    path('applyLoan/', views.applyLoan, name='applyLoan'),
    path('getLoans/', views.getLoans, name='getLoans'),
    path('searchLoanAccount/', views.searchLoanAccount, name='searchLoanAccount'),

    path('repayLoan/', views.repayLoan, name='repayLoan'),
    path('getLoanTransactions/', views.getLoanTransactions, name='getLoanTransactions'),

    #Library Management
    path("bookDetails/", views.bookDetails, name="bookDetails"),
    path("addMember/", views.add_member, name="addMember"),
    path("borrowBook/", views.borrow_book, name="borrowBook"),
    path("ReturnCode/", views.ReturnCode, name="ReturnCode"),
    path("viewBook/", views.viewBook, name="viewBook"),
    path("viewMember/", views.viewMember, name="viewMember"),
    path("viewBorrowRecords/", views.viewBorrowRecords, name="viewBorrowRecords")
]