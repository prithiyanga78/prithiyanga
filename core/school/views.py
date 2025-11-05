from django.shortcuts import render
from django.http import HttpResponse
from .models import School_data
from .forms import school_form
# Create your views here.
def school_view(request):
    if request.method =="POST":
        form = school_form(request.POST)
        if form.is_valid():
            form.save()
    return render(request, 'school.html', {'form':school_form()})


def school_list(request):
    schools = School_data.objects.all()
    return render(request, 'school_list.html', {'schools': schools})

def school_data(request, id):
    school = School_data.objects.get(id = id)
    return render(request, 'school_data.html', {'school':school})

def school_edit(request, id):
    school = School_data.objects.get(id = id)
    if request.method=="POST":
        form = school_form(request.POST, instance=school)
        if form.is_valid():
            form.save()
    return render(request, 'school.html', {"form":school_form(instance=school)})

def school_delete(request, id):
    school = School_data.objects.get(id = id)
    if school:
        school.delete()
        return HttpResponse('task deleted')
  
   