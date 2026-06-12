from django.shortcuts import get_object_or_404, render

from .models import Room


def room_list(request):
    rooms = Room.objects.order_by('name')
    return render(request, 'room/room_list.html', {'rooms': rooms})


def room_detail(request, slug):
    room = get_object_or_404(Room, slug=slug)
    messages = room.messages.select_related('user')
    return render(
        request,
        'room/room_detail.html',
        {
            'room': room,
            'messages': messages,
        },
    )
