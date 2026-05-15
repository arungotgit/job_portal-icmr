from django.db import models
from django.contrib.auth.models import User
from jobs.models import Job

class Application(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    stage = models.IntegerField(default=1)
    is_submitted = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'job')

    def __str__(self):
        return f"{self.user.username} - {self.job.title}"

class ApplicationBasic(models.Model):
    application = models.OneToOneField('Application', on_delete=models.CASCADE)

    advt_no = models.CharField(max_length=100)
    post_name = models.CharField(max_length=200)
    project_name = models.CharField(max_length=200)

    applicant_name = models.CharField(max_length=200)

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    sex = models.CharField(max_length=10, choices=GENDER_CHOICES)

    MARITAL_CHOICES = [
        ('Single', 'Single'),
        ('Married', 'Married'),
        ('Divorced', 'Divorced/Widow'),
    ]
    marital_status = models.CharField(max_length=20, choices=MARITAL_CHOICES)

    father_name = models.CharField(max_length=200)
    spouse_name = models.CharField(max_length=200, blank=True, null=True)

    dob = models.DateField()
    age = models.CharField(max_length=10)

    present_address = models.TextField()
    permanent_address = models.TextField()

    mobile_number = models.CharField(max_length=15)
    email = models.EmailField()

    pin_code = models.CharField(max_length=10)
    nation = models.CharField(max_length=100)

    CATEGORY_CHOICES = [
        ('gen', 'General'),
        ('sc', 'SC'),
        ('st', 'ST'),
        ('obc', 'OBC'),
    ]
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)

    def __str__(self):
        return self.applicant_name
    
    
class ApplicationStep2(models.Model):
    application = models.OneToOneField('Application', on_delete=models.CASCADE)

    current_activities = models.TextField(blank=True)
    statistical_software = models.TextField(blank=True)
    publications = models.TextField(blank=True)
    other_info = models.TextField(blank=True)

    declaration = models.BooleanField(default=False)
    place = models.CharField(max_length=200, blank=True)
    date = models.DateField(null=True, blank=True)
    
    
class EducationQualification(models.Model):
    application = models.ForeignKey('Application', on_delete=models.CASCADE)

    QUALIFICATION_CHOICES = [
        ('10th', '10th'),
        ('12th', '12th'),
        ('grad', 'Graduation'),
        ('pg', 'Post Graduation'),
        ('phd', 'Ph.D'),
        ('other', 'Others'),
    ]

    type = models.CharField(max_length=20, choices=QUALIFICATION_CHOICES)
    institute = models.CharField(max_length=200)
    year = models.IntegerField()
    percentage = models.CharField(max_length=20)
    
class Experience(models.Model):
    application = models.ForeignKey('Application', on_delete=models.CASCADE)

    organization = models.CharField(max_length=200)
    status = models.CharField(max_length=50)  # Central/State etc
    post = models.CharField(max_length=200)
    employment_type = models.CharField(max_length=50)  # Permanent/Contract

    from_date = models.DateField()
    to_date = models.DateField()

    pay_scale = models.CharField(max_length=100)
    work_nature = models.TextField()
    
class Referee(models.Model):
    application = models.ForeignKey('Application', on_delete=models.CASCADE)

    name = models.CharField(max_length=200)
    address = models.TextField()
    
    
class Certificate(models.Model):
    application = models.ForeignKey('Application', on_delete=models.CASCADE)

    CERT_CHOICES = [
        ('age', 'Age Certificate'),
        ('degree', 'Degree/Diploma'),
        ('experience', 'Experience Certificate'),
        ('caste', 'Caste Certificate'),
        ('govt', 'Govt Employee Docs'),
    ]

    certificate_type = models.CharField(max_length=50, choices=CERT_CHOICES)