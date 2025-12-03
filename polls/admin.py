from django.contrib import admin

from .models import Question,Choice




#class QuestionAdmin(admin.ModelAdmin):
 #   fields = ["pub_date", "question_text"]




#class QuestionAdmin(admin.ModelAdmin):
 #   fieldsets = [
   #     (None, {"fields": ["question_text"]}),
       # ("Date information", {"fields": ["pub_date"]}),
   # ]

class ChoiceInline(admin.StackedInline):
    model = Choice
    extra = 3

class QuestionAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]
    inlines = [ChoiceInline]



list_filter = ["03.12.25"]
list_display = ["question_text", "03.12.25"]

search_fields = ["question_text"]

admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)


