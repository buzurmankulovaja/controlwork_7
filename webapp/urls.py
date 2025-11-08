from django.urls import path

from webapp.views import GuestbookListView, GuestbookCreateView, GuestbookUpdateView, GuestbookDeleteView
#from webapp.views.comments import CreateCommentView, UpdateCommentView, DeleteCommentView

app_name = 'webapp'

#webapp:index
urlpatterns = [
    path('', GuestbookListView.as_view(), name='index'),
    path('add/', GuestbookCreateView.as_view(), name='add-guestbook'),
    path('<int:pk>/update/', GuestbookUpdateView.as_view(), name='guestbook-update'),
    path('<int:pk>/delete/', GuestbookDeleteView.as_view(), name='guestbook-delete'),
]