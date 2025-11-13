from cms.plugin_base import CMSPluginBase
from cms.plugin_pool import plugin_pool
from django.utils.translation import gettext_lazy as _
from .models import (
    TestimonialPlugin, GalleryPlugin, ContactFormPlugin,
    FAQPlugin, CallToActionPlugin, SocialFeedPlugin
)


@plugin_pool.register_plugin
class TestimonialCMSPlugin(CMSPluginBase):
    model = TestimonialPlugin
    name = _("Testimonial")
    render_template = "custom_plugins/testimonial.html"
    cache = False

    def render(self, context, instance, placeholder):
        context.update({
            'instance': instance,
        })
        return context


@plugin_pool.register_plugin
class GalleryCMSPlugin(CMSPluginBase):
    model = GalleryPlugin
    name = _("Image Gallery")
    render_template = "custom_plugins/gallery.html"
    cache = False

    def render(self, context, instance, placeholder):
        context.update({
            'instance': instance,
            'images': instance.images.all(),
        })
        return context


@plugin_pool.register_plugin
class ContactFormCMSPlugin(CMSPluginBase):
    model = ContactFormPlugin
    name = _("Contact Form")
    render_template = "custom_plugins/contact_form.html"
    cache = False

    def render(self, context, instance, placeholder):
        context.update({
            'instance': instance,
        })
        return context


@plugin_pool.register_plugin
class FAQCMSPlugin(CMSPluginBase):
    model = FAQPlugin
    name = _("FAQ Section")
    render_template = "custom_plugins/faq.html"
    cache = False

    def render(self, context, instance, placeholder):
        context.update({
            'instance': instance,
            'faq_items': instance.faq_items.all(),
        })
        return context


@plugin_pool.register_plugin
class CallToActionCMSPlugin(CMSPluginBase):
    model = CallToActionPlugin
    name = _("Call to Action")
    render_template = "custom_plugins/cta.html"
    cache = False

    def render(self, context, instance, placeholder):
        context.update({
            'instance': instance,
        })
        return context


@plugin_pool.register_plugin
class SocialFeedCMSPlugin(CMSPluginBase):
    model = SocialFeedPlugin
    name = _("Social Feed")
    render_template = "custom_plugins/social_feed.html"
    cache = False

    def render(self, context, instance, placeholder):
        from social_features.models import Comment, Like
        
        items = []
        
        if instance.feed_type in ['comments', 'all']:
            comments = Comment.objects.filter(is_active=True)[:instance.items_count]
            items.extend([{'type': 'comment', 'data': c} for c in comments])
        
        if instance.feed_type in ['likes', 'all']:
            likes = Like.objects.all()[:instance.items_count]
            items.extend([{'type': 'like', 'data': l} for l in likes])
        
        # Sort by created_at
        items.sort(key=lambda x: x['data'].created_at, reverse=True)
        items = items[:instance.items_count]
        
        context.update({
            'instance': instance,
            'feed_items': items,
        })
        return context
