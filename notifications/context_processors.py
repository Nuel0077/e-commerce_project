
def notification_counter(request):
    if request.user.is_authenticated:
        unread_notifications = request.user.notifications.filter(
            is_read=False
        ).count()
    else:
        unread_notifications = 0

    return {
        'unread_notifications': unread_notifications
    }
