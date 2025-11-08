from django.db.models import Q
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .forms.guestbooks import GuestbookForm
from django.urls import reverse_lazy
from django.shortcuts import  get_object_or_404, redirect
from django.contrib import messages
from .models import Guestbook


class GuestbookListView(ListView):
    model = Guestbook
    template_name = "partial/guestbook_list.html"
    context_object_name = "records"
    ordering = ['-created_at']

    def get_queryset(self):
        return Guestbook.objects.filter(status='active').order_by('-created_at')




class GuestbookCreateView(CreateView):
    model = Guestbook
    form_class = GuestbookForm
    template_name = 'guestbooks/guestbook_create.html'
    success_url = reverse_lazy('webapp:index')

class GuestbookUpdateView(UpdateView):
    model = Guestbook
    form_class = GuestbookForm
    template_name = 'guestbooks/guestbook_update.html'
    success_url = reverse_lazy('webapp:index')

class GuestbookDeleteView(DeleteView):
    model = Guestbook
    form_class = GuestbookForm
    template_name = 'guestbooks/guestbook_delete.html'
    success_url = reverse_lazy('webapp:index')

    def post(self, request, *args, **kwargs):
        record = self.get_object()

        if 'cancel' in request.POST or request.POST.get('confirm_email', '').strip() != record.author_email:
            if 'cancel' not in request.POST:
                messages.error(request, "E-mail не совпадает. Удаление отменено.")
            return redirect(self.success_url)

        record.delete()
        messages.success(request, "Запись успешно удалена.")
        return redirect(self.success_url)