import logging
from django.shortcuts import render, redirect
from django.views.generic import FormView, TemplateView
from django.http import JsonResponse
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings

from .models import ContactMessage
from .forms import ContactForm

logger = logging.getLogger(__name__)

def send_inquiry_notification(inquiry):
    """
    Modular Email Notification Architecture.
    Can be enabled via SMTP or SendGrid/AWS SES.
    """
    subject = f"[Vanguard Labs Inquiry] {inquiry.service_interested} - {inquiry.name}"
    message_body = f"""
New Client Inquiry Received:

Name: {inquiry.name}
Email: {inquiry.email}
Company: {inquiry.company or 'N/A'}
Phone: {inquiry.phone or 'N/A'}
Budget: {inquiry.project_budget}
Service Interested: {inquiry.service_interested}
Timeline: {inquiry.timeline}

Description:
{inquiry.project_description}
    """
    try:
        send_mail(
            subject=subject,
            message=message_body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.DEFAULT_FROM_EMAIL],
            fail_silently=True
        )
    except Exception as e:
        logger.error(f"Failed to send email notification: {e}")


class ContactFormView(FormView):
    template_name = 'contact/contact.html'
    form_class = ContactForm

    def form_valid(self, form):
        inquiry = form.save()
        
        # Trigger notification framework
        send_inquiry_notification(inquiry)

        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({
                'status': 'success',
                'message': 'Thank you! Your inquiry has been transmitted to our senior engineering team. We will respond within 24 hours.'
            })
        
        messages.success(self.request, 'Thank you! Your project inquiry has been submitted successfully.')
        return redirect('contact:success')

    def form_invalid(self, form):
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            errors = {field: errors[0] for field, errors in form.errors.items()}
            return JsonResponse({
                'status': 'error',
                'errors': errors,
                'message': 'Please fix the validation errors below.'
            }, status=400)
            
        messages.error(self.request, 'There were errors in your form submission. Please review the highlighted fields.')
        return super().form_invalid(form)


class ContactSuccessView(TemplateView):
    template_name = 'contact/contact_success.html'
