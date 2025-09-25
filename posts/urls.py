from django.urls import path
from .views import (
    PostListView,
    PostArchivedListView,
    PostDraftListView
)

urlpatterns = [
    path("list/", PostListView.as_view(), name="list"),
    path("drafts/list/", PostDraftListView.as_view(), name="draft_list"),
    path("archived/list/", PostArchivedListView.as_view(), name="archived_list"),
]