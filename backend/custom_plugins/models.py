from django.db import models
from cms.models import CMSPlugin
from filer.fields.image import FilerImageField


class TestimonialPlugin(CMSPlugin):
    """
    Plugin for displaying testimonials
    """
    author_name = models.CharField(max_length=100)
    author_title = models.CharField(max_length=100, blank=True)
    author_image = FilerImageField(
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='testimonial_author_images'
    )
    testimonial_text = models.TextField()
    rating = models.IntegerField(
        default=5,
        choices=[(i, i) for i in range(1, 6)],
        help_text="Rating from 1 to 5 stars"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Testimonial by {self.author_name}"


class GalleryPlugin(CMSPlugin):
    """
    Plugin for image galleries
    """
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    """
    Individual images for gallery
    """
    gallery = models.ForeignKey(
        GalleryPlugin,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = FilerImageField(
        on_delete=models.CASCADE,
        related_name='gallery_images'
    )
    title = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    position = models.IntegerField(default=0)

    class Meta:
        ordering = ['position']

    def __str__(self):
        return self.title or f"Image {self.position}"


class ContactFormPlugin(CMSPlugin):
    """
    Plugin for contact forms
    """
    title = models.CharField(max_length=200, default="Contact Us")
    email_to = models.EmailField(help_text="Email address to receive form submissions")
    success_message = models.CharField(
        max_length=200,
        default="Thank you for your message. We will get back to you soon!"
    )
    show_phone_field = models.BooleanField(default=True)
    show_company_field = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class ContactSubmission(models.Model):
    """
    Store contact form submissions
    """
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    company = models.CharField(max_length=100, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Contact from {self.name} - {self.subject}"


class FAQPlugin(CMSPlugin):
    """
    Plugin for FAQ sections
    """
    title = models.CharField(max_length=200, default="Frequently Asked Questions")

    def __str__(self):
        return self.title


class FAQItem(models.Model):
    """
    Individual FAQ items
    """
    faq_plugin = models.ForeignKey(
        FAQPlugin,
        on_delete=models.CASCADE,
        related_name='faq_items'
    )
    question = models.CharField(max_length=300)
    answer = models.TextField()
    position = models.IntegerField(default=0)

    class Meta:
        ordering = ['position']

    def __str__(self):
        return self.question


class CallToActionPlugin(CMSPlugin):
    """
    Plugin for Call-to-Action sections
    """
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    button_text = models.CharField(max_length=50, default="Learn More")
    button_link = models.CharField(max_length=500)
    background_image = FilerImageField(
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='cta_background_images'
    )
    background_color = models.CharField(
        max_length=7,
        default="#007bff",
        help_text="Hex color code (e.g., #007bff)"
    )

    def __str__(self):
        return self.title


class SocialFeedPlugin(CMSPlugin):
    """
    Plugin to display social feed (recent comments, likes)
    """
    title = models.CharField(max_length=200, default="Recent Activity")
    feed_type = models.CharField(
        max_length=20,
        choices=[
            ('comments', 'Recent Comments'),
            ('likes', 'Recent Likes'),
            ('all', 'All Activity'),
        ],
        default='all'
    )
    items_count = models.IntegerField(default=10, help_text="Number of items to display")

    def __str__(self):
        return self.title
