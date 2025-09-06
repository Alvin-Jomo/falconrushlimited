# orders/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from .models import Order

@receiver(post_save, sender=Order)
def send_order_status_email(sender, instance, created, **kwargs):
    if not created:  # Only send emails on updates, not creation
        # Get the previous status from the original instance if available
        if hasattr(instance, '_previous_status'):
            previous_status = instance._previous_status
        else:
            previous_status = None
            
        # Only send email if status changed
        if previous_status != instance.status:
            subject = f'Order #{instance.order_number} status updated'
            context = {
                'order': instance,
                'status_display': instance.get_status_display(),
            }
            html_message = render_to_string('emails/order_status_update.html', context)
            plain_message = render_to_string('emails/order_status_update.txt', context)
            
            send_mail(
                subject,
                plain_message,
                settings.DEFAULT_FROM_EMAIL,
                [instance.customer.email],
                html_message=html_message,
                fail_silently=False,
            )

# Add this to your Order model to track previous status
def save(self, *args, **kwargs):
    if self.pk:  # If the instance already exists
        original = Order.objects.get(pk=self.pk)
        self._previous_status = original.status
    super().save(*args, kwargs)