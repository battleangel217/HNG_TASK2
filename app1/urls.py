from django.urls import path
from .views import ValueViews, GetValueViews, NaturalLanguageView

urlpatterns = [
    path('', ValueViews.as_view(), name="value"),
    path('/{<str:string_value>}', GetValueViews.as_view(), name="get_value"),
    path('/filter-by-natural-language', NaturalLanguageView.as_view(), name="natural language")
]