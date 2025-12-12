from django.contrib import admin
from Admin.models import Intelligent, Course, Category, Question1, Answer, QuizResult, Payment

# Register your models here.
admin.site.register(Intelligent)
admin.site.register(Course)
admin.site.register(Category)

class AnswerAdmin(admin.StackedInline):
    model = Answer
class QuestionAdmin(admin.ModelAdmin):
    inlines = [AnswerAdmin]
admin.site.register(Question1, QuestionAdmin)
admin.site.register(Answer)
admin.site.register(QuizResult)

class PaymentAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'payment_method', 'status', 'payment_date')
    search_fields = ('user__name', 'course__cname', 'payment_method')
    list_filter = ('payment_method', 'status', 'payment_date')

    # Optional: Mask card number for security purposes
    def get_card_number(self, obj):
        return f"**** **** **** {obj.card_number[-4:]}" if obj.card_number else "N/A"
    get_card_number.short_description = 'Card Number'

    def get_cvv(self, obj):
        return "****" if obj.cvv else "N/A"
    get_cvv.short_description = 'CVV'

    # You could use this for a more compact view of card details
    list_display = ('user', 'course', 'payment_method', 'get_card_number', 'get_cvv', 'status', 'payment_date')

admin.site.register(Payment, PaymentAdmin)

