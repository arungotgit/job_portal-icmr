from pyexpat.errors import messages

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import (
    Application,
    ApplicationBasic,
    ApplicationStep2,
    EducationQualification,
    Experience,
    Referee,
    Certificate
)

from jobs.models import Job
from django.contrib import messages

# 🔹 START APPLICATION
@login_required
def start_application(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    existing_application = Application.objects.filter(
        user=request.user,
        job=job
    ).first()

    #CASE 1: already submitted → block
    if existing_application and existing_application.is_submitted:
        messages.warning(request, "You have already applied for this job.")

        # return redirect('job_detail', id=job.id)
        return redirect('job_list')

    #CASE 2: partially filled → resume
    if existing_application:
        if existing_application.stage == 1:
            return redirect('step1', app_id=existing_application.id)
        elif existing_application.stage == 2:
            return redirect('step2', app_id=existing_application.id)

    #CASE 3: new application
    application = Application.objects.create(
        user=request.user,
        job=job,
        stage=1
    )

    return redirect('step1', app_id=application.id)


#STEP 1
@login_required
def step1(request, app_id):
    application = get_object_or_404(Application, id=app_id)

    basic = ApplicationBasic.objects.filter(application=application).first()

    if request.method == 'POST':
        ApplicationBasic.objects.update_or_create(
            application=application,
            defaults={
                'advt_no': request.POST.get('advt_no'),
                'post_name': request.POST.get('post_name'),
                'project_name': request.POST.get('project_name'),

                'applicant_name': request.POST.get('applicant_name'),
                'sex': request.POST.get('sex'),
                'marital_status': request.POST.get('marital_status'),

                'father_name': request.POST.get('father_name'),
                'spouse_name': request.POST.get('spouse_name'),

                'dob': request.POST.get('dob'),
                'age': request.POST.get('age'),

                'present_address': request.POST.get('present_address'),
                'permanent_address': request.POST.get('permanent_address'),

                'mobile_number': request.POST.get('mobile_number'),
                'email': request.POST.get('email'),

                'pin_code': request.POST.get('pin_code'),
                'nation': request.POST.get('nation'),

                'category': request.POST.get('category'),
            }
        )

        application.stage = 2
        application.save()

        return redirect('step2', app_id=application.id)

    return render(request, 'step1.html', {
        'application': application,
        'basic': basic,
        'job': application.job
    })


#STEP 2 (FINAL SUBMIT)
@login_required
def step2(request, app_id):
    application = get_object_or_404(Application, id=app_id)

    qualifications = ["10th", "12th", "Graduation", "Post Graduation", "PhD", "Others"]

    if request.method == 'POST':

        # MAIN TEXT DATA
        ApplicationStep2.objects.update_or_create(
            application=application,
            defaults={
                'current_activities': request.POST.get('current_activities'),
                'statistical_software': request.POST.get('software'),
                'publications': request.POST.get('publications'),
                'other_info': request.POST.get('other_info'),
                'place': request.POST.get('place'),
                'date': request.POST.get('date'),
                'declaration': True if request.POST.get('declaration') else False,
            }
        )

        # EDUCATION SAVE (6 rows fixed)
        EducationQualification.objects.filter(application=application).delete()

        for i, q in enumerate(qualifications, start=1):
            EducationQualification.objects.create(
                application=application,
                type=q,
                institute=request.POST.get(f'edu_institute_{i}'),
                year=request.POST.get(f'edu_year_{i}') or 0,
                percentage=request.POST.get(f'edu_marks_{i}')
            )

        # EXPERIENCE SAVE (dynamic rows)
        Experience.objects.filter(application=application).delete()

        orgs = request.POST.getlist('org[]')
        statuses = request.POST.getlist('status[]')
        posts = request.POST.getlist('post[]')
        types = request.POST.getlist('type[]')
        from_dates = request.POST.getlist('from[]')
        to_dates = request.POST.getlist('to[]')
        pays = request.POST.getlist('pay[]')
        works = request.POST.getlist('work[]')

        for i in range(len(orgs)):
            if orgs[i]:  # skip empty rows
                Experience.objects.create(
                    application=application,
                    organization=orgs[i],
                    status=statuses[i],
                    post=posts[i],
                    employment_type=types[i],
                    from_date=from_dates[i] if from_dates[i] else None,
                    to_date=to_dates[i] if to_dates[i] else None,
                    pay_scale=pays[i],
                    work_nature=works[i]
                )

        # REFEREES SAVE
        Referee.objects.filter(application=application).delete()

        Referee.objects.create(
            application=application,
            name=request.POST.get('ref_name_1'),
            address=request.POST.get('ref_address_1')
        )

        Referee.objects.create(
            application=application,
            name=request.POST.get('ref_name_2'),
            address=request.POST.get('ref_address_2')
        )

        # CERTIFICATES SAVE
        Certificate.objects.filter(application=application).delete()

        certs = request.POST.getlist('cert[]')

        for c in certs:
            Certificate.objects.create(
                application=application,
                certificate_type=c
            )

        # FINAL SUBMIT MARK
        application.stage = 99
        application.is_submitted = True
        application.save()

        return redirect('job_list')

    return render(request, 'step2.html', {
        'application': application,
        'qualifications': qualifications
    })