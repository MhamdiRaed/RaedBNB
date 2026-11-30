from django.db.models import Q

from .models import ConversationMessage


def unread_message_count(request):
    if not request.user.is_authenticated:
        return {"unread_message_count": 0}

    unread_count = (
        ConversationMessage.objects.filter(
            Q(conversation__client=request.user)
            | Q(conversation__landlord=request.user),
            is_read=False,
        )
        .exclude(sender=request.user)
        .count()
    )
    return {"unread_message_count": unread_count}
