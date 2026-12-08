from django.urls import path

from .views import (
    SourceListView,
    bulk_candidate_action,
    edit_mailbox,
    manual_import_view,
    retry_source,
    save_mailbox,
    sync_platform_alerts,
    toggle_mailbox,
)

urlpatterns = [
    path("", SourceListView.as_view(), name="list"),
    path("manual-import/", manual_import_view, name="manual_import"),
    path("mailboxes/add/", save_mailbox, name="mailbox_add"),
    path("mailboxes/<int:pk>/edit/", edit_mailbox, name="mailbox_edit"),
    path("mailboxes/<int:pk>/sync/", sync_platform_alerts, name="sync_platform_alerts"),
    path("mailboxes/<int:pk>/toggle/", toggle_mailbox, name="mailbox_toggle"),
    path("bulk/", bulk_candidate_action, name="bulk"),
    path("<int:pk>/retry/", retry_source, name="retry"),
]
