from django.urls import path
from .views import school_delete, school_view, school_list, school_data, school_edit
urlpatterns = [
    path('school/', school_view),
    path('list/', school_list),
    path('data/<int:id>', school_data),
    path('edit/<int:id>', school_edit),
    path('delete/<int:id>', school_delete)
]