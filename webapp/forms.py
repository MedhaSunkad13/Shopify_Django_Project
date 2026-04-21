from .models import Admission, Book, Member, BorrowRecord
from django import forms

class AdmissionForm(forms.ModelForm):
    class Meta:
        model = Admission
        fields = ['name', 'course', 'email', 'gender', 'phone', 'photo_tag']

        labels = {
            'name' : 'Student Name',
            'course' : 'Select Course',
            'email' : 'Student Email',
            'gender' : 'Student Gender',
            'phone' : 'Student Contact',
            'photo_tag': 'Upload Image'
        }

        widgets = {
            'name': forms.TextInput(attrs={'placeholder' : 'Enter Name'}),
            'course' : forms.Select(attrs={'placeholder' : 'Choose the course'}),
            'email' : forms.TextInput(attrs={'placeholder' : 'Enter your email id'}),
            'gender': forms.RadioSelect(),
            'phone' : forms.TextInput(attrs={'placeholder' : 'Enter Phone No.', 'type' : 'tel'}),
            'photo_tag' : forms.FileInput(attrs={'type' : 'file'})
        }

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'category', 'isAvailable']

        labels = {
            'title' : 'Book Title',
            'category' : "Category of Book",
            'author' : 'Name of Author',
            'isAvailable' : 'Available'
        }

        widgets = {
            'title' : forms.TextInput(attrs={'placeholder' : 'Enter Title'}),
            'category' : forms.Select(),
            'author' : forms.TextInput(attrs={'placeholder' : 'Enter author name'}),
            'isAvailable' : forms.CheckboxInput()
        }

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['name', 'gender', 'email']

        labels = {
            'name' : "Customer Name",
            'gender' : "Customer Gender",
            'email' : "Customer Email",
        }

        widgets = {
            'name' : forms.TextInput(attrs={'placeholder' : 'Enter your name'}),
            'gender' : forms.RadioSelect(attrs={'style': 'display:inline-block;'}),
            'email' : forms.TextInput(attrs={'placeholder' : 'Enter your email id'}),
            # 'membership_date': forms.DateInput(attrs={'type': 'date'})
        }

class BorrowForm(forms.ModelForm):
    class Meta:
        model = BorrowRecord
        fields = ['member', 'book']

    #Override fields to customize drop-downs
    member = forms.ModelChoiceField(queryset=Member.objects.all(), 
                                        empty_label='--Select a Member--')
    book = forms.ModelChoiceField(queryset=Book.objects.filter(isAvailable=True), 
                                      empty_label='--Select an available Book--')

class ReturnForm(forms.Form):
    borrowcode = forms.ModelChoiceField(
        queryset=BorrowRecord.objects.filter(return_date__isnull=True),
        empty_label="--Select Borrow Record--"
    )